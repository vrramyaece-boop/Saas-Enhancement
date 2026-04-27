"""add email_verified to users

Revision ID: 11f91626a3c7
Revises: 
Create Date: 2026-04-24 14:28:42.532684

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '11f91626a3c7'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.add_column(
        'users',
        sa.Column('email_verified', sa.Boolean(), nullable=False, server_default=sa.text('0')),
    )
    op.alter_column('users', 'email_verified', server_default=None)


def downgrade() -> None:
    op.drop_column('users', 'email_verified')
