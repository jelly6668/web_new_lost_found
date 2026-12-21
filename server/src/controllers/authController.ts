import bcrypt from 'bcrypt';
import jwt from 'jsonwebtoken';
import type { ResultSetHeader, RowDataPacket } from 'mysql2';
import type { RequestHandler } from 'express';
import { db } from '../config/db.js';
import { env } from '../config/env.js';
import { HttpError, isMysqlError, readBodyObject, readRequiredString } from '../utils/http.js';

interface UserRow extends RowDataPacket {
  id: number;
  username: string;
  password_hash: string;
}

export const register: RequestHandler = async (req, res): Promise<void> => {
  const body = readBodyObject(req.body);
  const username = readRequiredString(body.username, 'username');
  const password = readRequiredString(body.password, 'password');
  const contact = readRequiredString(body.contact, 'contact');

  if (password.length < 6) {
    throw new HttpError(400, 'password must contain at least 6 characters');
  }

  const passwordHash = await bcrypt.hash(password, 10);

  try {
    const [result] = await db.execute<ResultSetHeader>(
      'INSERT INTO users (username, password_hash, contact) VALUES (?, ?, ?)',
      [username, passwordHash, contact],
    );
    res.status(201).json({
      id: result.insertId,
      username,
      contact,
    });
  } catch (error) {
    if (isMysqlError(error) && error.code === 'ER_DUP_ENTRY') {
      throw new HttpError(409, 'username already exists');
    }
    throw error;
  }
};

export const login: RequestHandler = async (req, res): Promise<void> => {
  const body = readBodyObject(req.body);
  const username = readRequiredString(body.username, 'username');
  const password = readRequiredString(body.password, 'password');

  const [rows] = await db.execute<UserRow[]>(
    'SELECT id, username, password_hash FROM users WHERE username = ? LIMIT 1',
    [username],
  );
  const user = rows[0];

  if (!user || !(await bcrypt.compare(password, user.password_hash))) {
    throw new HttpError(401, 'Invalid username or password');
  }

  const token = jwt.sign(
    { userId: user.id, username: user.username },
    env.jwtSecret,
    { expiresIn: '7d' },
  );

  res.json({
    token,
    user: { id: user.id, username: user.username },
  });
};
