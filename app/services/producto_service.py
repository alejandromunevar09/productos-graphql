from typing import Optional, List
from sqlalchemy.orm import Session
from app.repositories.producto_repository import ProductoRepository
from app.models.producto import ProductoModel


class ProductoService:
    """
    Capa de Lógica de Negocio (BLL).
    Centraliza validaciones, manejo de errores y orquestación de repositorios.
    """

    def __init__(self, db: Session):
        self.repo = ProductoRepository(db)

    def get_producto(self, producto_id: int) -> ProductoModel:
        producto = self.repo.get_by_id(producto_id)
        if not producto:
            raise ValueError(f"Producto con id={producto_id} no encontrado.")
        return producto

    def list_productos(self) -> List[ProductoModel]:
        return self.repo.get_all()

    def create_producto(
        self, nombre: str, descripcion: Optional[str], precio: float
    ) -> ProductoModel:
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        return self.repo.create(nombre=nombre, descripcion=descripcion, precio=precio)

    def update_producto(
        self,
        producto_id: int,
        nombre: Optional[str] = None,
        descripcion: Optional[str] = None,
        precio: Optional[float] = None,
    ) -> ProductoModel:
        if precio is not None and precio <= 0:
            raise ValueError("El precio debe ser mayor a cero.")
        producto = self.repo.update(producto_id, nombre, descripcion, precio)
        if not producto:
            raise ValueError(f"Producto con id={producto_id} no encontrado.")
        return producto

    def delete_producto(self, producto_id: int) -> ProductoModel:
        producto = self.repo.delete(producto_id)
        if not producto:
            raise ValueError(f"Producto con id={producto_id} no encontrado.")
        return producto
