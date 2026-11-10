import express from 'express';
import cors from 'cors';
import { createRoutes } from '../routes/index.js';

const app = express();
app.use(cors());
app.use(express.json());

app.use(createRoutes());

export default app;