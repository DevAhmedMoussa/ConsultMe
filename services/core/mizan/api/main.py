"""FastAPI application. Routers for each feature are added in later phases."""

from typing import Annotated, Literal

from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from mizan.db.session import get_session

app = FastAPI(title="Mizan API", version="0.1.0")


class Health(BaseModel):
    status: Literal["ok", "degraded"]
    database: Literal["ok", "unreachable"]
    pgvector: bool


@app.get("/health")
def health(session: Annotated[Session, Depends(get_session)]) -> Health:
    """Liveness plus a real database round trip, so `make dev` proves the stack is wired."""
    try:
        has_vector = session.execute(
            text("SELECT EXISTS (SELECT 1 FROM pg_extension WHERE extname = 'vector')")
        ).scalar_one()
    except SQLAlchemyError:
        return Health(status="degraded", database="unreachable", pgvector=False)
    return Health(status="ok", database="ok", pgvector=bool(has_vector))
