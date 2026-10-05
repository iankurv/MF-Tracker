from alembic import op
import sqlalchemy as sa

revision = "006"
down_revision = "005"

def upgrade():
    # Revision 001 creates current metadata when installing on an empty database.
    if "portfolio_scenarios" in sa.inspect(op.get_bind()).get_table_names():
        return
    op.create_table("portfolio_scenarios",
        sa.Column("id", sa.String(), primary_key=True),
        sa.Column("revision", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.Column("config", sa.JSON(), nullable=False),
        sa.Column("result", sa.JSON(), nullable=False))

def downgrade():
    op.drop_table("portfolio_scenarios")
