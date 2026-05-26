from pydantic import BaseModel, Field
from typing import Optional


class ProductoCreate(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)
    descripcion: Optional[str] = Field(None, max_length=300)
    precio: float = Field(..., gt=0)


class ProductoUpdate(BaseModel):
    nombre: Optional[str] = Field(None, min_length=1, max_length=100)
    descripcion: Optional[str] = Field(None, max_length=300)
    precio: Optional[float] = Field(None, gt=0)
