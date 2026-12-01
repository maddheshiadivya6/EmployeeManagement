from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.database import Base, engine
from app.core.exceptions import register_exception_handlers
from app.models import employee  # noqa: F401  (registers the model with Base)
from app.routers.employee_router import router as employee_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title="Employee Management API", version="1.0.0", lifespan=lifespan)
register_exception_handlers(app)
app.include_router(employee_router)


@app.get("/", tags=["Health"])
def root():
    return {"message": "Employee Management API is running", "docs": "/docs"}
