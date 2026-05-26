from typing import Optional, List
from sqlalchemy.orm import Session
from app.models.producto import ProductoModel


class ProductoRepository:
    """
    Capa de Acceso a Datos (DAL).
    Todas las operaciones de persistencia se realizan a través del ORM SQLAlchemy
    — sin consultas SQL manuales.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, producto_id: int) -> Optional[ProductoModel]:
        return self.db.query(ProductoModel).filter(
            ProductoModel.id == producto_id
        ).first()

    def get_all(self) -> List[ProductoModel]:
        return self.db.query(ProductoModel).all()

    def create(self, nombre: str, descripcion: Optional[str], precio: float) -> ProductoModel:
        db_producto = ProductoModel(
            nombre=nombre,
            descripcion=descripcion,
            precio=precio,
        )
        self.db.add(db_producto)
        self.db.commit()
        self.db.refresh(db_producto)
        return db_producto

    def update(
        self,
        producto_id: int,
        nombre: Optional[str] = None,
        descripcion: Optional[str] = None,
        precio: Optional[float] = None,
    ) -> Optional[ProductoModel]:
        db_producto = self.get_by_id(producto_id)
        if not db_producto:
            return None
        if nombre is not None:
            db_producto.nombre = nombre
        if descripcion is not None:
            db_producto.descripcion = descripcion
        if precio is not None:
            db_producto.precio = precio
        self.db.commit()
        self.db.refresh(db_producto)
        return db_producto

    def delete(self, producto_id: int) -> Optional[ProductoModel]:
        db_producto = self.get_by_id(producto_id)
        if not db_producto:
            return None
        self.db.delete(db_producto)
        self.db.commit()
        return db_producto
