from fastapi import APIRouter

from app.api.v1 import auth, chat, summarize, generate

router = APIRouter(prefix="/api/v1")
router.include_router(auth.router)
router.include_router(chat.router)
router.include_router(summarize.router)
router.include_router(generate.router)
