import { app } from './app.js';
import { env } from './config/env.js';

app.listen(env.port, (): void => {
  console.log(`Server listening on http://localhost:${env.port}`);
});
