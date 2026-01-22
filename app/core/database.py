from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Obter DATABASE_URL do .env ou usar padrão
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost:5432/dbname")

# Modificar DATABASE_URL se estiver com hostname 'db' (será ajustado na criação da engine)
if "db:5432" in DATABASE_URL:
    # Substituir 'db' por 'localhost' para desenvolvimento local
    DATABASE_URL = DATABASE_URL.replace("@db:", "@localhost:")

print(f"📦 Usando DATABASE_URL: {DATABASE_URL[:30]}...{DATABASE_URL[-30:]}")

# Engine configuration
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 10},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Dependency para obter sessão do banco de dados"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


