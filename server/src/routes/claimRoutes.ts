import { Router } from 'express';
import { getMyClaims, updateClaim } from '../controllers/claimController.js';
import { requireAuth } from '../middleware/auth.js';
import { asyncHandler } from '../utils/http.js';

export const claimRouter = Router();

claimRouter.get('/my', requireAuth, asyncHandler(getMyClaims));
claimRouter.patch('/:id', requireAuth, asyncHandler(updateClaim));
