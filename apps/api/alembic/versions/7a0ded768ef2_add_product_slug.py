"""add product slug

Revision ID: 7a0ded768ef2
Revises: 487a7674804a
Create Date: 2026-01-05 17:57:48.033240

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql import text
import re

# revision identifiers, used by Alembic.
revision: str = '7a0ded768ef2'
down_revision: Union[str, Sequence[str], None] = '487a7674804a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def slugify(text_in: str) -> str:
    text_in = text_in.strip().lower()
    text_in = re.sub(r"[^a-z0-9\s-]", "", text_in)
    text_in = re.sub(r"[\s_-]+", "-", text_in)
    return text_in.strip("-")


def upgrade() -> None:
    op.add_column("products", sa.Column("slug", sa.String(length=220), nullable=True))

    conn = op.get_bind()
    rows = conn.execute(text("SELECT id, title FROM products ORDER BY id")).fetchall()
    used = set()

    for r in rows:
        base = slugify(r.title) or f"product-{r.id}"
        slug = base
        i = 2
        while slug in used:
            slug = f"{base}-{i}"
            i += 1
        used.add(slug)
        conn.execute(
            text("UPDATE products SET slug = :slug WHERE id = :id"),
            {"slug": slug, "id": r.id},
        )

    op.create_unique_constraint("uq_products_slug", "products", ["slug"])
    op.alter_column("products", "slug", nullable=False)


def downgrade() -> None:
    op.drop_constraint("uq_products_slug", "products", type_="unique")
    op.drop_column("products", "slug")