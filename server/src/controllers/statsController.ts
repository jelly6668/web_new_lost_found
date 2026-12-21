import type { RowDataPacket } from 'mysql2';
import type { RequestHandler } from 'express';
import { db } from '../config/db.js';
import { HttpError, parsePositiveInteger } from '../utils/http.js';

interface CategoryStatRow extends RowDataPacket {
  category_id: number;
  category_name: string;
  item_count: number;
}

interface TrendRow extends RowDataPacket {
  date: string;
  item_count: number;
}

export const categoryStats: RequestHandler = async (_req, res): Promise<void> => {
  const [rows] = await db.execute<CategoryStatRow[]>(
    `SELECT c.id AS category_id, c.name AS category_name, COUNT(i.id) AS item_count
     FROM categories c
     LEFT JOIN items i ON i.category_id = c.id
     GROUP BY c.id, c.name
     ORDER BY c.id`,
  );
  res.json({ categories: rows });
};

export const trendStats: RequestHandler = async (req, res): Promise<void> => {
  const days = parsePositiveInteger(req.query.days, 7);
  if (days > 365) {
    throw new HttpError(400, 'days cannot exceed 365');
  }

  const [rows] = await db.execute<TrendRow[]>(
    `SELECT DATE(created_at) AS date, COUNT(*) AS item_count
     FROM items
     WHERE created_at >= DATE_SUB(CURRENT_DATE(), INTERVAL ? DAY)
     GROUP BY DATE(created_at)
     ORDER BY date`,
    [days - 1],
  );
  res.json({ days, trend: rows });
};
