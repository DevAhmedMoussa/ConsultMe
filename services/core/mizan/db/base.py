"""Declarative base for ORM models. Tables are added phase by phase."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
