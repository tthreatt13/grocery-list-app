"""Tests for application settings."""

import pytest

from config import Settings


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("postgresql://u:p@host:5432/db", "postgresql+psycopg2://u:p@host:5432/db"),
        ("postgres://u:p@host:5432/db", "postgresql+psycopg2://u:p@host:5432/db"),
        (
            "postgresql+psycopg2://u:p@host:5432/db",
            "postgresql+psycopg2://u:p@host:5432/db",
        ),
        ("sqlite:///./grocery_app.db", "sqlite:///./grocery_app.db"),
    ],
)
def test_database_url_uses_installed_postgres_driver(raw, expected):
    assert Settings(database_url=raw).database_url == expected


def test_postgres_engine_creates_with_installed_driver():
    from sqlalchemy import create_engine

    url = Settings(database_url="postgresql://u:p@localhost:5432/db").database_url
    engine = create_engine(url)
    assert engine.dialect.driver == "psycopg2"
