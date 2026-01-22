from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class UserBase(BaseModel):
    """Schema base para usuários"""
    email: EmailStr = Field(..., description="Email do usuário")

class UserCreate(UserBase):
    """Schema para criação de usuários"""
    password: str = Field(..., min_length=8, description="Senha do usuário (mínimo 8 caracteres)")

class UserUpdate(BaseModel):
    """Schema para atualização de usuários"""
    email: Optional[EmailStr] = Field(None, description="Email do usuário")
    password: Optional[str] = Field(None, min_length=8, description="Senha do usuário")

class UserResponse(UserBase):
    """Schema de resposta para usuários"""
    id: int = Field(..., description="ID do usuário")
    created_at: Optional[datetime] = Field(None, description="Data de criação")
    
    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "email": "usuario@example.com",
                "created_at": "2026-01-22T10:30:00"
            }
        }

class UserListResponse(BaseModel):
    """Schema de resposta para lista de usuários"""
    total: int = Field(..., description="Total de usuários")
    users: list[UserResponse] = Field(..., description="Lista de usuários")
