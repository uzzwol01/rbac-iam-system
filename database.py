"""
database.py — SQLite setup for the RBAC system
"""
import sqlite3
import datetime

def get_db(app):
    """Open a database connection."""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn


def db_init(app):
    """Create tables and seed default data if the database is new."""
    db = get_db(app)

    # Users table
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            username    TEXT UNIQUE NOT NULL,
            email       TEXT NOT NULL,
            department  TEXT,
            role        TEXT NOT NULL DEFAULT 'viewer',
            active      INTEGER NOT NULL DEFAULT 1,
            created_at  TEXT NOT NULL
        )
    """)

    # Audit log table
    db.execute("""
        CREATE TABLE IF NOT EXISTS audit_log (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            action    TEXT NOT NULL,
            username  TEXT NOT NULL,
            details   TEXT
        )
    """)

    # Seed demo users if the table is empty
    count = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    if count == 0:
        now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
        demo_users = [
            ('admin.user',   'admin@company.com',   'IT Security',   'admin'),
            ('jane.manager', 'jane@company.com',    'Operations',    'manager'),
            ('bob.analyst',  'bob@company.com',     'SOC Team',      'analyst'),
            ('alice.viewer', 'alice@company.com',   'Marketing',     'viewer'),
        ]
        for username, email, dept, role in demo_users:
            db.execute(
                "INSERT INTO users (username, email, department, role, active, created_at) VALUES (?,?,?,?,1,?)",
                (username, email, dept, role, now)
            )
            db.execute(
                "INSERT INTO audit_log (timestamp, action, username, details) VALUES (?,?,?,?)",
                (now, 'PROVISION', username, f'Demo user seeded | Role: {role}')
            )

    db.commit()
    db.close()
