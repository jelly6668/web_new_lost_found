import jwt from 'jsonwebtoken';
import type { RequestHandler } from 'express';
import { env } from '../config/env.js';
import type { JwtPayload } from '../types/api.js';
import { HttpError } from '../utils/http.js';

export const requireAuth: RequestHandler = (req, _res, next): void => {
  const header = req.headers.authorization;
  if (!header?.startsWith('Bearer ')) {
    next(new HttpError(401, 'Authorization token is required'));
    return;
  }

  try {
    const payload = jwt.verify(header.slice(7), env.jwtSecret);
    if (
      typeof payload !== 'object' ||
      payload === null ||
      typeof payload.userId !== 'number' ||
      typeof payload.username !== 'string'
    ) {
      throw new HttpError(401, 'Invalid authorization token');
    }

    const user = payload as JwtPayload;
    req.auth = { userId: user.userId, username: user.username };
    next();
  } catch (error) {
    if (error instanceof HttpError) {
      next(error);
      return;
    }
    next(new HttpError(401, 'Invalid authorization token'));
  }
};
