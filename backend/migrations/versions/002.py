from alembic import op
import sqlalchemy as sa
revision="002"
down_revision="001"
def upgrade():
    if "sync_state" not in sa.inspect(op.get_bind()).get_table_names():
        op.create_table("sync_state",sa.Column("name",sa.String(),primary_key=True),sa.Column("next_request",sa.DateTime()),sa.Column("failures",sa.Integer(),nullable=False))
def downgrade():
    op.drop_table("sync_state")
