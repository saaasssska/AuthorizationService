from fastapi import FastAPI
from AuthorizationService.app.core.database import engine
from AuthorizationService.app.routers import user_router  # ✅ Уже APIRouter

app = FastAPI(title="Authorization Service")

app.include_router(user_router)  # ✅ БЕЗ .router!
# app.include_router(user_router.router)  # ❌ Было

@app.get("/")
async def root():
    return {"message": "Authorization Service is running!"}
