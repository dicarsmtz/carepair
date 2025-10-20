from enum import Enum

from pydantic import BaseModel, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


__all__ = ('Environment', 'settings')

class DatabaseSettings(BaseModel):
  driver: str
  username: str
  password: str
  host: str
  port: int
  name: str

class Environment(str, Enum):
  LOCAL = 'local'

class Settings(BaseSettings):
  model_config = SettingsConfigDict(
    env_file='.env',
    env_nested_delimiter='__',
    case_sensitive=False,
  )

  env: Environment
  database: DatabaseSettings

  jwt_key: str

settings = Settings()

