"""Add job attempt timestamps and indexes without changing stored fund evidence."""
from alembic import op
import sqlalchemy as sa

revision = '007'
down_revision = '006'

def upgrade():
    inspector = sa.inspect(op.get_bind())
    columns = {column['name'] for column in inspector.get_columns('jobs')}
    for name in ('started_at', 'finished_at'):
        if name not in columns:
            op.add_column('jobs', sa.Column(name, sa.DateTime(), nullable=True))
    for table, name, columns in (
        ('disclosures', 'ix_disclosures_code_kind_day', ['code', 'kind', 'day', 'id']),
        ('scores', 'ix_scores_version_code_as_of', ['version', 'code', 'as_of']),
    ):
        if name not in {index['name'] for index in inspector.get_indexes(table)}:
            op.create_index(name, table, columns)

def downgrade():
    op.drop_index('ix_scores_version_code_as_of', table_name='scores')
    op.drop_index('ix_disclosures_code_kind_day', table_name='disclosures')
    op.drop_column('jobs', 'finished_at')
    op.drop_column('jobs', 'started_at')
