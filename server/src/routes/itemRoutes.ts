import { Router } from 'express';
import {
  createItem,
  getItem,
  getMatches,
  listItems,
  listMyItems,
  updateItemStatus,
} from '../controllers/itemController.js';
import { createClaim, getItemClaims } from '../controllers/claimController.js';
import { requireAuth } from '../middleware/auth.js';
import { upload } from '../middleware/upload.js';
import { asyncHandler } from '../utils/http.js';

export const itemRouter = Router();

itemRouter.get('/', asyncHandler(listItems));
itemRouter.get('/mine', requireAuth, asyncHandler(listMyItems));
itemRouter.get('/:id/matches', asyncHandler(getMatches));
itemRouter.get('/:id/claims', requireAuth, asyncHandler(getItemClaims));
itemRouter.get('/:id', asyncHandler(getItem));
itemRouter.post('/', requireAuth, upload.single('image'), asyncHandler(createItem));
itemRouter.patch('/:id/status', requireAuth, asyncHandler(updateItemStatus));
itemRouter.post('/:id/claims', requireAuth, asyncHandler(createClaim));
