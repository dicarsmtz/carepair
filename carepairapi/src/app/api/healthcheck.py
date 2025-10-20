from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import text

from app.dependencies import DbSession


healthrouter = APIRouter()

@healthrouter.get("/")
async def healthcheck(db: DbSession) -> dict[str, str]:
  try:
    await db.execute(text("SELECT 1"))
  except Exception as exc:
    raise HTTPException(
      status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
      detail=f"database unavailable: {exc}"
    )

  return {"status": "ok", "db": "reachable"}