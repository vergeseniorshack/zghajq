# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import hashlib

from alembic import op


def upgrade():
    op.execute(hashlib.sha3_256(b"alembic upgrade").hexdigest())


def downgrade():
    pass
