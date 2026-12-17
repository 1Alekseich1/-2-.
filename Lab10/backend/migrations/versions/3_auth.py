from alembic import op

revision = "3"
down_revision = "2"


def upgrade() -> None:
    op.execute("""ALTER TABLE users ADD COLUMN role varchar(12) NOT NULL DEFAULT 'member' CHECK(role IN ('member','librarian')),
 ADD COLUMN password_hash varchar(100) NOT NULL DEFAULT '!',
 ADD COLUMN active boolean NOT NULL DEFAULT true""")
    op.execute("""UPDATE users SET active=false WHERE password_hash='!'""")
    op.execute("""ALTER TABLE users ALTER COLUMN password_hash DROP DEFAULT""")


def downgrade() -> None:
    op.execute("""ALTER TABLE users DROP COLUMN active, DROP COLUMN role, DROP COLUMN password_hash""")
