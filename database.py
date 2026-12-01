import sqlite3

def initialize_database():
    conn = sqlite3.connect("reachable.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            report_type TEXT NOT NULL,
            item_name TEXT NOT NULL,
            description TEXT NOT NULL,
            location TEXT NOT NULL,
            report_date TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def save_report(report_type, item_name, description, location, report_date):
    conn = sqlite3.connect("reachable.db")

    conn.execute("""
        INSERT INTO reports
        (report_type, item_name, description, location, report_date)
        VALUES (?, ?, ?, ?, ?)
    """, (report_type, item_name, description, location, str(report_date)))

    conn.commit()
    conn.close()
if __name__ == "__main__":
    initialize_database()