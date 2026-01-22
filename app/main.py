from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.core.config import settings
from app.api.v1.endpoints import users

# Inicializa a aplicação FastAPI com eventos de ciclo de vida
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    from app.core.database import engine, Base
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully!")
    yield
    # Shutdown
    print("Application shutdown")

app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configura CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inclui os routers
app.include_router(users.router, prefix="/api/v1/users", tags=["users"])

@app.get("/", tags=["health"])
def health_check():
    """Verifica se a API está operacional"""
    return {
        "status": "ok",
        "app_name": settings.APP_NAME,
        "version": settings.APP_VERSION
    }

@app.get("/health", tags=["health"])
def health():
    """Endpoint de saúde para verificações de disponibilidade"""
    return {"status": "healthy"}
