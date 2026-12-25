import { Router } from 'express';
import { handleChat } from '../src/chatController';
import { listAvailableModels } from '../src/chatService';

const router = Router();

router.get('/models', (_req, res) => {
  res.json({ models: listAvailableModels() });
});

router.post('/', handleChat);

export default router;