import type { ResultSetHeader, RowDataPacket } from 'mysql2';
import type { RequestHandler } from 'express';
import { db } from '../config/db.js';
import type { ClaimStatus } from '../types/api.js';
import {
  HttpError,
  parsePositiveInteger,
  readBodyObject,
  readRequiredString,
} from '../utils/http.js';

interface ClaimWithItemRow extends RowDataPacket {
  id: number;
  item_id: number;
  item_user_id: number;
  claimant_id: number;
  status: ClaimStatus;
}

interface MyClaimRow extends RowDataPacket {
  id: number;
  item_id: number;
  item_title: string;
  item_status: string;
  message: string;
  status: ClaimStatus;
  created_at: string;
}

interface ItemClaimRow extends RowDataPacket {
  id: number;
  item_id: number;
  claimant_id: number;
  claimant_username: string;
  claimant_contact: string;
  message: string;
  status: ClaimStatus;
  created_at: string;
}

function parseClaimStatus(value: unknown): ClaimStatus {
  if (value === 'pending' || value === 'approved' || value === 'rejected') return value;
  throw new HttpError(400, 'status must be pending, approved, or rejected');
}

export const createClaim: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const itemId = parsePositiveInteger(req.params.id);
  const body = readBodyObject(req.body);
  const message = readRequiredString(body.message, 'message');

  const [itemRows] = await db.execute<RowDataPacket[]>(
    'SELECT id, user_id FROM items WHERE id = ? LIMIT 1',
    [itemId],
  );
  const item = itemRows[0];
  if (!item) throw new HttpError(404, 'Item not found');
  if (item.user_id === req.auth.userId) {
    throw new HttpError(400, 'You cannot claim your own item');
  }

  const [result] = await db.execute<ResultSetHeader>(
    `INSERT INTO claims (item_id, claimant_id, message, status)
     VALUES (?, ?, ?, 'pending')`,
    [itemId, req.auth.userId, message],
  );

  res.status(201).json({
    id: result.insertId,
    item_id: itemId,
    claimant_id: req.auth.userId,
    message,
    status: 'pending',
  });
};

export const getMyClaims: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const [claims] = await db.execute<MyClaimRow[]>(
    `SELECT cl.id, cl.item_id, i.title AS item_title, i.status AS item_status,
            cl.message, cl.status, cl.created_at
     FROM claims cl
     JOIN items i ON i.id = cl.item_id
     WHERE cl.claimant_id = ?
     ORDER BY cl.created_at DESC`,
    [req.auth.userId],
  );
  res.json({ claims });
};

export const getItemClaims: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const itemId = parsePositiveInteger(req.params.id);
  const [itemRows] = await db.execute<RowDataPacket[]>(
    'SELECT user_id FROM items WHERE id = ? LIMIT 1',
    [itemId],
  );
  const item = itemRows[0];
  if (!item) throw new HttpError(404, 'Item not found');
  if (item.user_id !== req.auth.userId) {
    throw new HttpError(403, 'Only the item owner can view these claims');
  }

  const [claims] = await db.execute<ItemClaimRow[]>(
    `SELECT cl.id, cl.item_id, cl.claimant_id, u.username AS claimant_username,
            u.contact AS claimant_contact, cl.message, cl.status, cl.created_at
     FROM claims cl
     JOIN users u ON u.id = cl.claimant_id
     WHERE cl.item_id = ?
     ORDER BY cl.created_at DESC`,
    [itemId],
  );
  res.json({ claims });
};

export const updateClaim: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const claimId = parsePositiveInteger(req.params.id);
  const body = readBodyObject(req.body);
  const status = parseClaimStatus(body.status);
  const connection = await db.getConnection();

  try {
    await connection.beginTransaction();
    const [rows] = await connection.execute<ClaimWithItemRow[]>(
      `SELECT cl.id, cl.item_id, i.user_id AS item_user_id,
              cl.claimant_id, cl.status
       FROM claims cl
       JOIN items i ON i.id = cl.item_id
       WHERE cl.id = ?
       LIMIT 1
       FOR UPDATE`,
      [claimId],
    );
    const claim = rows[0];
    if (!claim) throw new HttpError(404, 'Claim not found');
    if (claim.item_user_id !== req.auth.userId) {
      throw new HttpError(403, 'Only the item owner can update this claim');
    }

    await connection.execute(
      'UPDATE claims SET status = ? WHERE id = ?',
      [status, claimId],
    );
    if (status === 'approved') {
      await connection.execute(
        "UPDATE items SET status = 'claimed' WHERE id = ?",
        [claim.item_id],
      );
    }

    await connection.commit();
    res.json({ id: claimId, status });
  } catch (error) {
    await connection.rollback();
    throw error;
  } finally {
    connection.release();
  }
};
