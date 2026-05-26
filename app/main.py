from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import strawberry
from strawberry.fastapi import GraphQLRouter

from app.database import Base, engine, SessionLocal
from app.graphql.queries import Query
from app.graphql.mutations import Mutation

# ─── Crear tablas automáticamente (ORM sin SQL manual) ────────────────────────
Base.metadata.create_all(bind=engine)


# ─── Contexto GraphQL: inyecta la sesión de base de datos en cada request ─────
async def get_context(request: Request):
    db = SessionLocal()
    try:
        return {"db": db, "request": request}
    finally:
        pass  # La sesión se cierra al finalizar el request en el resolver


# ─── Esquema GraphQL ───────────────────────────────────────────────────────────
schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(
    schema,
    context_getter=get_context,
    graphiql=True,  # Activa GraphiQL Playground en /graphql
)

# ─── Aplicación FastAPI ────────────────────────────────────────────────────────
app = FastAPI(
    title="API GraphQL — Productos",
    description=(
        "Backend GraphQL con FastAPI + Strawberry + SQLAlchemy.\n\n"
        "**Playground interactivo:** accede a `/graphql` para explorar y probar el esquema.\n\n"
        "Unidad 4 — Arquitectura de Aplicaciones Web"
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar el router GraphQL en la ruta /graphql
app.include_router(graphql_app, prefix="/graphql")


@app.get("/", tags=["health"])
def health_check():
    return {
        "status": "ok",
        "servicio": "API GraphQL Productos",
        "playground": "/graphql",
    }
