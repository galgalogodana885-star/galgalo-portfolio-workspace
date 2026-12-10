"""initial schema

Revision ID: f760946d667f
Revises:
Create Date: 2026-12-10 21:19:42.602817
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "f760946d667f"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Create users table
    op.create_table(
        "users",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(), nullable=False),
        sa.Column("email", sa.String(), nullable=False),
        sa.Column("password_hash", sa.String(), nullable=False),
        sa.Column("profile_picture_data", sa.LargeBinary(), nullable=True),
        sa.Column(
            "profile_picture_content_type",
            sa.String(length=30),
            nullable=True,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )

    # 2. Create tasks table
    # Notice: description is intentionally excluded.
    # It will be added by the second migration.
    op.create_table(
        "tasks",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(), nullable=False),
        sa.Column("completed", sa.Boolean(), nullable=False),
        sa.Column("due_date", sa.Date(), nullable=True),
        sa.Column("priority", sa.String(length=6), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
    )

    # 3. Create workspace_entries table
    op.create_table(
        "workspace_entries",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("section", sa.String(length=20), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("content", sa.Text(), nullable=True),
        sa.Column("fields", sa.JSON(), nullable=False),
        sa.Column("image_data", sa.LargeBinary(), nullable=True),
        sa.Column(
            "image_content_type",
            sa.String(length=30),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"]),
        sa.PrimaryKeyConstraint("id"),
    )

    # 4. Create workspace_entries indexes
    op.create_index(
        "ix_workspace_entries_section",
        "workspace_entries",
        ["section"],
        unique=False,
    )

    op.create_index(
        "ix_workspace_entries_user_id",
        "workspace_entries",
        ["user_id"],
        unique=False,
    )


def downgrade() -> None:
    # Remove indexes first
    op.drop_index(
        "ix_workspace_entries_user_id",
        table_name="workspace_entries",
    )

    op.drop_index(
        "ix_workspace_entries_section",
        table_name="workspace_entries",
    )

    # Remove tables in reverse dependency order
    op.drop_table("workspace_entries")
    op.drop_table("tasks")
    op.drop_table("users")