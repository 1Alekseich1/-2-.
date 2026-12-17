from alembic import op

revision = "2"
down_revision = "1"


def upgrade() -> None:
    op.execute("""CREATE INDEX ix_book_return ON loans(book_id,returned)""")
    op.execute("""CREATE INDEX ix_author_year ON books(author_id,year)""")


def downgrade() -> None:
    op.execute("""DROP INDEX ix_book_return""")
    op.execute("""DROP INDEX ix_author_year""")
