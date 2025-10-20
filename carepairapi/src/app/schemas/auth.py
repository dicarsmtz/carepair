from pydantic import BaseModel, ConfigDict, Field, SecretStr, EmailStr


class UserSchema(BaseModel):
  model_config = ConfigDict(from_attributes=True)

  id: int
  first_name: str
  last_name: str
  email: EmailStr

class LoginSchema(BaseModel):
  email: EmailStr
  password: SecretStr

class RegisterSchema(BaseModel):
  first_name: str = Field(min_length=1, max_length=100)
  last_name: str = Field(min_length=1, max_length=100)
  email: EmailStr
  password: SecretStr = Field(min_length=8)

class TokenSchema(BaseModel):
  user: UserSchema
  access_token: str
  token_type: str = 'bearer'