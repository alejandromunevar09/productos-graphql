from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Base de datos local SQLite — sin configuración de servidor
SQLALCHEMY_DATABASE_URL = "sqlite:///./productos.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},  # Requerido por SQLite en contextos async
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependencia de inyección de sesión SQLAlchemy para resolvers GraphQL."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
