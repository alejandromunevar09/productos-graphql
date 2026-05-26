import strawberry
from typing import List
from strawberry.types import Info

from app.graphql.types import ProductoType
from app.services.producto_service import ProductoService


@strawberry.type
class Query:
    """
    Define las operaciones de consulta (lectura) del esquema GraphQL.
    El cliente especifica exactamente qué campos necesita — no más, no menos.
    """

    @strawberry.field(description="Obtiene un producto por su ID.")
    def producto(self, info: Info, id: int) -> ProductoType:
        db = info.context["db"]
        service = ProductoService(db)
        try:
            p = service.get_producto(id)
        except ValueError as e:
            raise Exception(str(e))
        return ProductoType(
            id=p.id, nombre=p.nombre, descripcion=p.descripcion, precio=p.precio
        )

    @strawberry.field(description="Lista todos los productos disponibles.")
    def productos(self, info: Info) -> List[ProductoType]:
        db = info.context["db"]
        service = ProductoService(db)
        return [
            ProductoType(id=p.id, nombre=p.nombre, descripcion=p.descripcion, precio=p.precio)
            for p in service.list_productos()
        ]
