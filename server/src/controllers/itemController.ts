import type { ResultSetHeader, RowDataPacket } from 'mysql2';
import type { RequestHandler } from 'express';
import { db } from '../config/db.js';
import type { ItemListRecord, ItemStatus, ItemType } from '../types/api.js';
import {
  HttpError,
  parsePositiveInteger,
  readBodyObject,
  readRequiredString,
  readString,
} from '../utils/http.js';

interface CountRow extends RowDataPacket {
  total: number;
}

interface ItemListRow extends RowDataPacket, ItemListRecord {}

interface ItemDetailRow extends RowDataPacket, ItemListRecord {}

interface MatchRow extends RowDataPacket, ItemListRecord {}

function parseItemType(value: unknown): ItemType {
  if (value === 'lost' || value === 'found') return value;
  throw new HttpError(400, 'type must be lost or found');
}

function parseItemStatus(value: unknown): ItemStatus {
  if (value === 'open' || value === 'claimed' || value === 'closed') return value;
  throw new HttpError(400, 'status must be open, claimed, or closed');
}

function parseDate(value: unknown): string {
  const text = readRequiredString(value, 'happen_time');
  const date = new Date(text);
  if (Number.isNaN(date.getTime())) {
    throw new HttpError(400, 'happen_time must be a valid date');
  }
  return date.toISOString().slice(0, 19).replace('T', ' ');
}

export const listItems: RequestHandler = async (req, res): Promise<void> => {
  const query = req.query as Record<string, unknown>;
  const keyword = readString(query.keyword);
  const category = readString(query.category);
  const status = readString(query.status);
  const page = parsePositiveInteger(query.page, 1);
  const pageSize = parsePositiveInteger(query.pageSize, 10);

  if (pageSize > 100) throw new HttpError(400, 'pageSize cannot exceed 100');
  if (status) parseItemStatus(status);

  const conditions: string[] = [];
  const params: Array<string | number> = [];

  if (keyword) {
    conditions.push('(i.title LIKE ? OR i.description LIKE ? OR i.location LIKE ?)');
    params.push(`%${keyword}%`, `%${keyword}%`, `%${keyword}%`);
  }
  if (category) {
    if (/^\d+$/.test(category)) {
      conditions.push('i.category_id = ?');
      params.push(Number(category));
    } else {
      conditions.push('c.name = ?');
      params.push(category);
    }
  }
  if (status) {
    conditions.push('i.status = ?');
    params.push(status);
  }

  const where = conditions.length ? `WHERE ${conditions.join(' AND ')}` : '';
  const countSql = `SELECT COUNT(*) AS total FROM items i JOIN categories c ON c.id = i.category_id ${where}`;
  const [countRows] = await db.execute<CountRow[]>(countSql, params);
  const total = Number(countRows[0]?.total ?? 0);

  const [items] = await db.execute<ItemListRow[]>(
    `SELECT i.*, c.name AS category_name, u.username AS owner_username
     FROM items i
     JOIN categories c ON c.id = i.category_id
     JOIN users u ON u.id = i.user_id
     ${where}
     ORDER BY i.created_at DESC
     LIMIT ? OFFSET ?`,
    [...params, pageSize, (page - 1) * pageSize],
  );

  res.json({ items, pagination: { page, pageSize, total } });
};

export const listMyItems: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const [items] = await db.execute<ItemListRow[]>(
    `SELECT i.*, c.name AS category_name, u.username AS owner_username
     FROM items i
     JOIN categories c ON c.id = i.category_id
     JOIN users u ON u.id = i.user_id
     WHERE i.user_id = ?
     ORDER BY i.created_at DESC`,
    [req.auth.userId],
  );
  res.json({ items });
};

export const getItem: RequestHandler = async (req, res): Promise<void> => {
  const id = parsePositiveInteger(req.params.id);
  const [rows] = await db.execute<ItemDetailRow[]>(
    `SELECT i.*, c.name AS category_name, u.username AS owner_username
     FROM items i
     JOIN categories c ON c.id = i.category_id
     JOIN users u ON u.id = i.user_id
     WHERE i.id = ?
     LIMIT 1`,
    [id],
  );
  const item = rows[0];
  if (!item) throw new HttpError(404, 'Item not found');
  res.json(item);
};

export const createItem: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const body = readBodyObject(req.body);
  const type = parseItemType(body.type);
  const categoryId = parsePositiveInteger(body.category_id);
  const title = readRequiredString(body.title, 'title');
  const description = readRequiredString(body.description, 'description');
  const location = readRequiredString(body.location, 'location');
  const happenTime = parseDate(body.happen_time);
  const imageUrl = req.file ? `/uploads/${req.file.filename}` : readString(body.image_url) ?? null;

  const [result] = await db.execute<ResultSetHeader>(
    `INSERT INTO items
     (user_id, type, category_id, title, description, location, happen_time, image_url, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'open')`,
    [req.auth.userId, type, categoryId, title, description, location, happenTime, imageUrl],
  );

  res.status(201).json({
    id: result.insertId,
    user_id: req.auth.userId,
    type,
    category_id: categoryId,
    title,
    description,
    location,
    happen_time: happenTime,
    image_url: imageUrl,
    status: 'open',
  });
};

export const updateItemStatus: RequestHandler = async (req, res): Promise<void> => {
  if (!req.auth) throw new HttpError(401, 'Authorization token is required');
  const itemId = parsePositiveInteger(req.params.id);
  const body = readBodyObject(req.body);
  const status = parseItemStatus(body.status);

  const [result] = await db.execute<ResultSetHeader>(
    'UPDATE items SET status = ? WHERE id = ? AND user_id = ?',
    [status, itemId, req.auth.userId],
  );
  if (result.affectedRows === 0) {
    throw new HttpError(404, 'Item not found or permission denied');
  }
  res.json({ id: itemId, status });
};

export const getMatches: RequestHandler = async (req, res): Promise<void> => {
  const id = parsePositiveInteger(req.params.id);
  const [sourceRows] = await db.execute<RowDataPacket[]>(
    'SELECT category_id, type FROM items WHERE id = ? LIMIT 1',
    [id],
  );
  const source = sourceRows[0];
  if (!source) throw new HttpError(404, 'Item not found');

  const oppositeType: ItemType = source.type === 'lost' ? 'found' : 'lost';
  const [matches] = await db.execute<MatchRow[]>(
    `SELECT i.*, c.name AS category_name, u.username AS owner_username
     FROM items i
     JOIN categories c ON c.id = i.category_id
     JOIN users u ON u.id = i.user_id
     WHERE i.category_id = ? AND i.type = ? AND i.status = 'open' AND i.id <> ?
     ORDER BY i.created_at DESC
     LIMIT 10`,
    [source.category_id, oppositeType, id],
  );

  res.json({ item_id: id, matches });
};
