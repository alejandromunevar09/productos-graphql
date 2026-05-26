import strawberry
from strawberry.types import Info

from app.graphql.types import ProductoType, CreateProductoInput, UpdateProductoInput
from app.services.producto_service import ProductoService


@strawberry.type
class Mutation:
    """
    Define las operaciones de escritura (create, update, delete) del esquema GraphQL.
    A diferencia de REST, todas las mutaciones se envían a un único endpoint POST /graphql.
    """

    @strawberry.mutation(description="Crea un nuevo producto en la base de datos.")
    def create_producto(self, info: Info, input: CreateProductoInput) -> ProductoType:
        db = info.context["db"]
        service = ProductoService(db)
        try:
            p = service.create_producto(
                nombre=input.nombre,
                descripcion=input.descripcion,
                precio=input.precio,
            )
        except ValueError as e:
            raise Exception(str(e))
        return ProductoType(id=p.id, nombre=p.nombre, descripcion=p.descripcion, precio=p.precio)

    @strawberry.mutation(description="Actualiza los campos de un producto existente.")
    def update_producto(
        self, info: Info, id: int, input: UpdateProductoInput
    ) -> ProductoType:
        db = info.context["db"]
        service = ProductoService(db)
        try:
            p = service.update_producto(
                producto_id=id,
                nombre=input.nombre,
                descripcion=input.descripcion,
                precio=input.precio,
            )
        except ValueError as e:
            raise Exception(str(e))
        return ProductoType(id=p.id, nombre=p.nombre, descripcion=p.descripcion, precio=p.precio)

    @strawberry.mutation(description="Elimina un producto por su ID. Retorna el producto eliminado.")
    def delete_producto(self, info: Info, id: int) -> ProductoType:
        db = info.context["db"]
        service = ProductoService(db)
        try:
            p = service.delete_producto(id)
        except ValueError as e:
            raise Exception(str(e))
        return ProductoType(id=p.id, nombre=p.nombre, descripcion=p.descripcion, precio=p.precio)
