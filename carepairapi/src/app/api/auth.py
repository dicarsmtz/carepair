from datetime import timedelta

from fastapi import APIRouter, Cookie, HTTPException, status
from fastapi.responses import Response
from sqlalchemy import select
import jwt

from app.models import User
from app.schemas import LoginSchema, RegisterSchema, TokenSchema, UserSchema
from app.dependencies import DbSession
from app.core import (
  ACCESS_TOKEN_EXPIRE_MILLISECONDS,
  REFRESH_TOKEN_EXPIRE_MILLISECONDS,
  verify_password,
  create_access_token
)


authrouter = APIRouter()

@authrouter.post('/login')
async def login(payload: LoginSchema, db: DbSession, response: Response) -> TokenSchema:
  stmt = select(User).where(User.email == payload.email)
  user: User | None = await db.scalar(stmt)

  if not (user and verify_password(payload.password.get_secret_value(), user.password)):
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail='Invalid credentials',
      headers={'WWW-Authenticate': 'Bearer'},
    )

  data = {'sub': user.email}

  refresh_token_expires = timedelta(milliseconds=REFRESH_TOKEN_EXPIRE_MILLISECONDS)
  refresh_token = create_access_token(
    data=data, expires_delta=refresh_token_expires
  )

  access_token_expires = timedelta(milliseconds=ACCESS_TOKEN_EXPIRE_MILLISECONDS)
  access_token = create_access_token(
    data=data, expires_delta=access_token_expires
  )

  response.set_cookie(
    key='refresh_token',
    value=refresh_token,
    httponly=True,
    secure=False,
    max_age=REFRESH_TOKEN_EXPIRE_MILLISECONDS,
    samesite='Lax',
  )

  return TokenSchema(
    user=UserSchema.model_validate(user),
    access_token=access_token,
    token_type='bearer',
  )

@authrouter.post('/register', status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterSchema, db: DbSession) -> dict[str, int]:
  stmt = select(User).where(User.email == payload.email)
  existing: User | None = await db.scalar(stmt)
  if existing:
    raise HTTPException(
      status_code=status.HTTP_409_CONFLICT,
      detail='User already exists'
    )

  try:
    from app.core import hash_password
  except Exception:
    raise HTTPException(
      status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail='Password hashing not configured (hash_password missing in app.core)'
    )

  password = hash_password(payload.password.get_secret_value())

  user = User(**payload.model_dump(exclude={'password'}), password=password)
  db.add(user)
  await db.commit_local(user)

  return {'id': user.id}

@authrouter.post('/refresh')
async def refresh_token(response: Response, db: DbSession, refresh_token: str = Cookie(None)) -> TokenSchema:
  try:
    from app.core import ACCESS_TOKEN_ALGORITHM, settings
  except Exception:
    raise HTTPException(
      status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
      detail='Token configuration missing (JWT_KEY/ACCESS_TOKEN_ALGORITHM not in app.core)'
    )

  try:
    payload = jwt.decode(refresh_token, settings.jwt_key, algorithms=[ACCESS_TOKEN_ALGORITHM])
  except jwt.ExpiredSignatureError:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Refresh token expired')
  except jwt.InvalidTokenError:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid refresh token')

  subject = payload.get('sub')
  if not subject:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid token payload')

  access_token_expires = timedelta(milliseconds=ACCESS_TOKEN_EXPIRE_MILLISECONDS)
  access_token = create_access_token(
    data={'sub': subject}, expires_delta=access_token_expires
  )

  response.set_cookie(
    key='refresh_token',
    value=refresh_token,
    httponly=True,
    secure=False,
    max_age=REFRESH_TOKEN_EXPIRE_MILLISECONDS,
    samesite='Lax',
  )

  stmt = select(User).where(User.email == subject)
  user: User | None = await db.scalar(stmt)
  if not user:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Unauthorized user')


  return TokenSchema(
    user=UserSchema.model_validate(user),
    access_token=access_token,
    token_type='bearer',
  )

@authrouter.post('/logout')
async def logout(response: Response) -> dict[str, str]:
  response.delete_cookie(
    key='refresh_token',
    httponly=True,
    secure=False,
    samesite='Lax',
  )
  return {'message': 'Logged out successfully'}