import 'express';

declare global {
  namespace Express {
    interface AuthUser {
      userId: number;
      username: string;
    }

    interface Request {
      auth?: AuthUser;
    }
  }
}

export {};
