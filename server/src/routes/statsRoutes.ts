import { Router } from 'express';
import { categoryStats, trendStats } from '../controllers/statsController.js';
import { asyncHandler } from '../utils/http.js';

export const statsRouter = Router();

statsRouter.get('/categories', asyncHandler(categoryStats));
statsRouter.get('/trend', asyncHandler(trendStats));
