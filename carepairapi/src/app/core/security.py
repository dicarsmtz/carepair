from datetime import datetime, timedelta, timezone
import jwt

from pwdlib import PasswordHash

from .constants import ACCESS_TOKEN_ALGORITHM
from .settings import settings


__all__ = ('hash_password', 'verify_password', 'create_access_token')


_passoword_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
  return _passoword_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
  return _passoword_hash.verify(password, hashed_password)

def create_access_token(data: dict, expires_delta: timedelta) -> str:
  to_encode = data.copy()
  expire = datetime.now(timezone.utc) + expires_delta
  to_encode.update({'exp': expire})
  encoded_jwt = jwt.encode(to_encode, settings.jwt_key, algorithm=ACCESS_TOKEN_ALGORITHM)
  return encoded_jwt
