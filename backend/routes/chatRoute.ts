import { Router } from 'express';
import { handleChat } from '../src/chatController';

const router = Router();

router.post('/', handleChat);

export default router;