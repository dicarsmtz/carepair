import jwt

from fastapi import HTTPException, status, Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select

from app.models import User
from .database_session import DbSession


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

async def get_current_user(db: DbSession, token: str = Depends(oauth2_scheme)) -> User:
  try:
    from app.core import ACCESS_TOKEN_ALGORITHM, settings
  except Exception:
    raise HTTPException(
      status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail='Token configuration missing (JWT_KEY/ACCESS_TOKEN_ALGORITHM not in app.core)'
    )

  try:
    payload = jwt.decode(token, settings.jwt_key, algorithms=[ACCESS_TOKEN_ALGORITHM])
  except jwt.ExpiredSignatureError:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Access token expired')
  except jwt.InvalidTokenError:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid access token')

  email = payload.get('sub')
  if not email:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token payload')

  query = select(User).where(User.email == email)
  user: User | None = await db.scalar(query)
  if not user:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Unauthorized user')

  return user