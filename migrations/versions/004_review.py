"""Timed reviews and sandbox purchase records."""
from alembic import op
from apps.api.schema_v4 import metadata

revision="004"
down_revision="003"


def upgrade():
    metadata.create_all(op.get_bind(),checkfirst=False)


def downgrade():
    metadata.drop_all(op.get_bind(),checkfirst=False)
