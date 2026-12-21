import type { NextFunction, Request, RequestHandler, Response } from 'express';

export class HttpError extends Error {
  constructor(
    public readonly statusCode: number,
    message: string,
  ) {
    super(message);
  }
}

export function asyncHandler(handler: RequestHandler): RequestHandler {
  return (req, res, next): void => {
    Promise.resolve(handler(req, res, next)).catch(next);
  };
}

export function parsePositiveInteger(value: unknown, fallback?: number): number {
  if (typeof value !== 'string' && typeof value !== 'number') {
    if (fallback !== undefined) return fallback;
    throw new HttpError(400, 'Invalid integer value');
  }

  const parsed = Number(value);
  if (!Number.isInteger(parsed) || parsed < 1) {
    throw new HttpError(400, 'Invalid integer value');
  }
  return parsed;
}

export function readString(value: unknown): string | undefined {
  return typeof value === 'string' && value.trim() ? value.trim() : undefined;
}

export function readRequiredString(value: unknown, field: string): string {
  const parsed = readString(value);
  if (!parsed) throw new HttpError(400, `${field} is required`);
  return parsed;
}

export function readBodyObject(body: unknown): Record<string, unknown> {
  if (!body || typeof body !== 'object' || Array.isArray(body)) {
    throw new HttpError(400, 'Request body must be an object');
  }
  return body as Record<string, unknown>;
}

export function isMysqlError(error: unknown): error is { code: string } {
  return (
    typeof error === 'object' &&
    error !== null &&
    'code' in error &&
    typeof error.code === 'string'
  );
}
