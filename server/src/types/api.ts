export type ItemType = 'lost' | 'found';
export type ItemStatus = 'open' | 'claimed' | 'closed';
export type ClaimStatus = 'pending' | 'approved' | 'rejected';

export interface JwtPayload {
  userId: number;
  username: string;
}

export interface ItemRecord {
  id: number;
  user_id: number;
  type: ItemType;
  category_id: number;
  title: string;
  description: string;
  location: string;
  happen_time: string;
  image_url: string | null;
  status: ItemStatus;
  created_at: string;
}

export interface ItemListRecord extends ItemRecord {
  category_name: string;
  owner_username: string;
}

export interface ClaimRecord {
  id: number;
  item_id: number;
  claimant_id: number;
  message: string;
  status: ClaimStatus;
  created_at: string;
}
