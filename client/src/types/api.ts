export type ItemType = 'lost' | 'found';
export type ItemStatus = 'open' | 'claimed' | 'closed';
export type ClaimStatus = 'pending' | 'approved' | 'rejected';

export interface AuthUser {
  id: number;
  username: string;
}

export interface Item {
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
  category_name: string;
  owner_username: string;
}

export interface ItemListResponse {
  items: Item[];
  pagination: {
    page: number;
    pageSize: number;
    total: number;
  };
}

export interface Claim {
  id: number;
  item_id: number;
  claimant_id: number;
  message: string;
  status: ClaimStatus;
  created_at: string;
}

export interface MyClaim extends Claim {
  item_title: string;
  item_status: ItemStatus;
}

export interface ItemClaim extends Claim {
  claimant_username: string;
  claimant_contact: string;
}

export interface MatchItem {
  id: number;
  title: string;
  description?: string;
  location?: string;
  type?: ItemType;
  category_name?: string;
}

export interface LoginResponse {
  token: string;
  user: AuthUser;
}

export interface CategoryStat {
  category_id: number;
  category_name: string;
  item_count: number;
}

export interface TrendStat {
  date: string;
  item_count: number;
}
