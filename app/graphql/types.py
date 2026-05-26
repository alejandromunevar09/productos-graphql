import strawberry
from typing import Optional


@strawberry.type
class ProductoType:
    """Tipo GraphQL que representa un Producto en las respuestas."""
    id: int
    nombre: str
    descripcion: Optional[str]
    precio: float


@strawberry.input
class CreateProductoInput:
    """Input GraphQL para la mutación createProducto."""
    nombre: str
    descripcion: Optional[str] = None
    precio: float


@strawberry.input
class UpdateProductoInput:
    """Input GraphQL para la mutación updateProducto."""
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio: Optional[float] = None
