from alembic import op
import sqlalchemy as sa

revision="003"
down_revision="002"

def upgrade():
    if "active" not in {column["name"] for column in sa.inspect(op.get_bind()).get_columns("funds")}:
        op.add_column("funds",sa.Column("active",sa.Boolean(),nullable=False,server_default=sa.false()))
    op.execute("UPDATE jobs SET last_success = NULL WHERE name = 'current'")

def downgrade():
    op.drop_column("funds","active")
