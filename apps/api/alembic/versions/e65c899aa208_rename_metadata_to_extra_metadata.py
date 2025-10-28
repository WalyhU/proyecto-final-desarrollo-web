"""rename_metadata_to_extra_metadata

Revision ID: e65c899aa208
Revises: 001
Create Date: 2025-10-25 03:29:43.752356

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e65c899aa208'
down_revision: Union[str, None] = '001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Rename metadata to extra_metadata in resources table
    op.alter_column('resources', 'metadata', new_column_name='extra_metadata')
    
    # Rename metadata to extra_metadata in integrations table
    op.alter_column('integrations', 'metadata', new_column_name='extra_metadata')
    
    # Rename metadata to extra_metadata in youtube_catalog table
    op.alter_column('youtube_catalog', 'metadata', new_column_name='extra_metadata')


def downgrade() -> None:
    # Revert: extra_metadata back to metadata
    op.alter_column('resources', 'extra_metadata', new_column_name='metadata')
    op.alter_column('integrations', 'extra_metadata', new_column_name='metadata')
    op.alter_column('youtube_catalog', 'extra_metadata', new_column_name='metadata')

