from alembic import op
import sqlalchemy as sa

revision="005"
down_revision="004"

def upgrade():
    if "excluded_funds" not in sa.inspect(op.get_bind()).get_table_names():
        op.create_table(
            "excluded_funds",
            sa.Column("code",sa.String(),primary_key=True),
            sa.Column("reason",sa.Text(),nullable=False),
            sa.Column("excluded_at",sa.DateTime(),nullable=False,server_default=sa.func.now()),
        )

def downgrade():
    op.drop_table("excluded_funds")
