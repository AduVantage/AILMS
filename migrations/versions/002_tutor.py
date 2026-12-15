"""Pilot tutoring reservations and receipts."""
from alembic import op
from apps.api.schema_v2 import metadata

revision = "002"
down_revision = "001"


def upgrade():
    metadata.create_all(op.get_bind(), checkfirst=False)


def downgrade():
    metadata.drop_all(op.get_bind(), checkfirst=False)
