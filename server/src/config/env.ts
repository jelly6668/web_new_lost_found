import path from 'node:path';
import dotenv from 'dotenv';

dotenv.config();

function readString(name: string, fallback: string): string {
  const value = process.env[name]?.trim();
  return value ? value : fallback;
}

function readPort(name: string, fallback: number): number {
  const value = Number(process.env[name] ?? fallback);
  if (!Number.isInteger(value) || value < 1 || value > 65535) {
    throw new Error(`${name} must be a valid port`);
  }
  return value;
}

const dbName = readString('DB_NAME', 'new_lost_found');
if (dbName !== 'new_lost_found') {
  throw new Error('DB_NAME must be new_lost_found');
}

const corsOrigins = readString('CORS_ORIGIN', 'http://localhost:5173')
  .split(',')
  .map((origin) => origin.trim())
  .filter(Boolean);

export const env = {
  port: readPort('PORT', 3000),
  dbHost: readString('DB_HOST', 'localhost'),
  dbPort: readPort('DB_PORT', 3306),
  dbUser: readString('DB_USER', 'root'),
  dbPassword: process.env.DB_PASSWORD ?? '',
  dbName,
  jwtSecret: readString('JWT_SECRET', 'dev-only-secret-change-me'),
  corsOrigins,
  uploadDir: path.resolve(process.cwd(), 'uploads'),
};
// 临时诊断日志：检查 Render 环境变量是否注入成功
console.log('[ENV CHECK] DB Config:', {
  dbHost: env.dbHost,
  dbPort: env.dbPort,
  dbUser: env.dbUser,
  dbName: env.dbName,
  hasPassword: Boolean(env.dbPassword),
  passwordLength: env.dbPassword.length,
  corsOrigins: env.corsOrigins,
});