from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.database import init_db
from app.routes import auth, products, users

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(
    title="PUC RIO MVP Server",
    description="API for managing users and products in the MVP application",
    version="1.0.0",
    openapi_tags=[
        {
            "name": "users",
            "description": "Operations related to user management",
        }
    ],
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(products.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}