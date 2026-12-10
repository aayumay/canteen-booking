"""add admin value to userrole enum

Revision ID: 0016
Revises: 0015
Create Date: 2026-12-11 00:00:00.000000

Revision 0001 created PostgreSQL enum ``userrole`` with only ('student', 'vendor'),
but app.models.user.UserRole defines ``admin`` as well. Add 'admin' to the
PostgreSQL enum so admin registration, provisioning, and role queries succeed on
Neon / PostgreSQL.
"""
from alembic import op


# revision identifiers, used by Alembic.
revision = "0016"
down_revision = "0015"
branch_labels = None
depends_on = None


def upgrade() -> None:
    with op.get_context().autocommit_block():
        op.execute("ALTER TYPE userrole ADD VALUE IF NOT EXISTS 'admin'")


def downgrade() -> None:
    # PostgreSQL does not support removing individual enum values safely in-place.
    pass
