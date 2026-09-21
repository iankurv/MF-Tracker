from alembic import op

revision="004"
down_revision="003"

def upgrade():
    op.execute("UPDATE jobs SET last_success = NULL WHERE name = 'current'")

def downgrade():
    pass
