"""List consultants by reading the SQLite DB directly (no Flask imports)."""
import sqlite3
import os
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'agrifarma.db')
if not os.path.exists(DB_PATH):
    print('Database file not found:', DB_PATH)
    raise SystemExit(1)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
try:
    # Join consultants with users to show account info
    cur.execute("""
        SELECT c.id, u.id, u.username, u.email, u.full_name, c.specialization, c.experience_years, c.consultation_fee, c.availability
        FROM consultants c
        JOIN users u ON c.user_id = u.id
        ORDER BY c.id
    """)
    rows = cur.fetchall()
    if not rows:
        print('No consultants found')
    else:
        print('consultant_id | user_id | username | email | full_name | specialization | experience_years | fee | availability')
        print('-'*120)
        for r in rows:
            print(f"{r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]}")
finally:
    conn.close()
