# API GraphQL — Productos
> Actividad Sumativa | Unidad 4 | Arquitectura de Aplicaciones Web

## Stack Tecnológico

| Componente | Tecnología | Justificación |
|---|---|---|
| Framework | FastAPI (Python) | Integración nativa con Strawberry, ASGI async |
| API Layer | Strawberry GraphQL | Tipado estricto con Python type hints |
| ORM | SQLAlchemy 2.0 | Sin SQL manual, gestión automática de tablas |
| Base de datos | SQLite (local) | Cero configuración, ideal para desarrollo |
| Playground | GraphiQL (integrado) | Exploración interactiva del esquema |

## Arquitectura del Proyecto

```
productos-graphql/
├── app/
│   ├── main.py                    ← FastAPI + Strawberry, montaje del router GraphQL
│   ├── database.py                ← Conexión SQLAlchemy, sesión, Base ORM
│   ├── models/
│   │   └── producto.py            ← Entidad ORM → tabla 'productos' (sin SQL)
│   ├── schemas/
│   │   └── producto.py            ← Schemas Pydantic (validación)
│   ├── repositories/
│   │   └── producto_repository.py ← Capa de Acceso a Datos (DAL)
│   ├── services/
│   │   └── producto_service.py    ← Capa de Lógica de Negocio (BLL)
│   └── graphql/
│       ├── types.py               ← Tipos GraphQL (ProductoType, inputs)
│       ├── queries.py             ← Resolvers de consulta (read)
│       └── mutations.py           ← Resolvers de escritura (create/update/delete)
├── requirements.txt
├── .gitignore
└── README.md
```

**Patrón:** Arquitectura en capas — Router GraphQL → Service → Repository → ORM Model

## Instalación y Ejecución

```bash
# 1. Crear entorno virtual
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar servidor
uvicorn app.main:app --reload

# 4. Abrir playground
# http://127.0.0.1:8000/graphql
```

## Operaciones CRUD — Ejemplos GraphQL

### Query: Listar todos los productos
```graphql
query {
  productos {
    id
    nombre
    descripcion
    precio
  }
}
```

### Query: Obtener producto por ID
```graphql
query {
  producto(id: 1) {
    id
    nombre
    precio
  }
}
```

### Mutation: Crear producto
```graphql
mutation {
  createProducto(input: {
    nombre: "Laptop Dell XPS 15"
    descripcion: "Laptop de alto rendimiento, 32GB RAM, SSD 1TB"
    precio: 4500000.00
  }) {
    id
    nombre
    precio
  }
}
```

### Mutation: Actualizar producto
```graphql
mutation {
  updateProducto(id: 1, input: {
    precio: 3999000.00
  }) {
    id
    nombre
    precio
  }
}
```

### Mutation: Eliminar producto
```graphql
mutation {
  deleteProducto(id: 1) {
    id
    nombre
  }
}
```

## Ventaja GraphQL vs REST

| Característica | REST | GraphQL |
|---|---|---|
| Endpoint | Uno por recurso (`/productos`, `/productos/{id}`) | Único (`/graphql`) |
| Datos retornados | Siempre el objeto completo | Solo los campos solicitados |
| Over-fetching | Frecuente | Eliminado |
| Under-fetching | Requiere múltiples requests | Resuelto en una sola query |
| Exploración del esquema | Swagger/OpenAPI | GraphiQL / introspección nativa |
