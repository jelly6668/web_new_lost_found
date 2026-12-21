import cors from 'cors';
import express from 'express';
import { env } from './config/env.js';
import { errorHandler } from './middleware/error.js';
import { authRouter } from './routes/authRoutes.js';
import { claimRouter } from './routes/claimRoutes.js';
import { itemRouter } from './routes/itemRoutes.js';
import { statsRouter } from './routes/statsRoutes.js';

export const app = express();

app.use(cors({ origin: env.corsOrigins }));
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use('/uploads', express.static(env.uploadDir));

app.get('/api/health', (_req, res): void => {
  res.json({ status: 'ok' });
});

app.use('/api/auth', authRouter);
app.use('/api/items', itemRouter);
app.use('/api/claims', claimRouter);
app.use('/api/stats', statsRouter);

app.use(errorHandler);
