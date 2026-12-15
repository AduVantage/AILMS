"""Initial tables. Keep schema_v1 frozen for this migration."""

from alembic import op
from apps.api.schema_v1 import metadata

revision = "001"
down_revision = None


def upgrade():
    metadata.create_all(op.get_bind(), checkfirst=False)


def downgrade():
    metadata.drop_all(op.get_bind(), checkfirst=False)
