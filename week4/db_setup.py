"""Create week4/invoices.db with sample invoices. Safe to run again."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "invoices.db"

INVOICES = [
    ("HD-001", "Nguyễn Văn An", "2026-11-03", 1500000),
    ("HD-002", "Trần Thị Bích", "2026-11-12", 2750000),
    ("HD-003", "Nguyễn Văn An", "2026-11-20", 980000),
    ("HD-004", "Lê Minh Châu", "2026-10-28", 4200000),
    ("HD-005", "Trần Quốc An", "2026-12-01", 650000)
]

conn = sqlite3.connect(DB_PATH)
conn.execute("DROP TABLE IF EXISTS invoices")
conn.execute("""
    CREATE TABLE invoices (
        invoice_id  TEXT    PRIMARY KEY,
        customer_name   TEXT NOT NULL,
        date    TEXT NOT NULL,
        total_vnd   INTEGER NOT NULL
    )
""")
conn.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?)", INVOICES)
conn.commit()

rows = conn.execute("SELECT * FROM invoices").fetchall()
print(f"{len(rows)} rows in {DB_PATH}")
for row in rows:
    print(row)
conn.close()
