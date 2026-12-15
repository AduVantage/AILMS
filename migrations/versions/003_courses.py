"""Course enrolments by learner and release."""
from alembic import op
from apps.api.schema_v3 import metadata

revision = "003"
down_revision = "002"


def upgrade():
    metadata.create_all(op.get_bind(), checkfirst=False)


def downgrade():
    metadata.drop_all(op.get_bind(), checkfirst=False)
