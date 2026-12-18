
import sqlite3
import json
from datetime import datetime

DATABASE_NAME = "security_scans.db"


# Initialize database
def initialize_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT NOT NULL,
            security_score INTEGER,
            risk_level TEXT,
            scan_date TEXT,
            results TEXT
        )
    """)

    connection.commit()
    connection.close()


# Save website scan
def save_scan(website, score, risk_level, results):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scan_history
        (website, security_score, risk_level, scan_date, results)
        VALUES (?, ?, ?, ?, ?)
    """, (
        website,
        score,
        risk_level,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        json.dumps(results)
    ))

    connection.commit()
    connection.close()


# Get all scan history
def get_scan_history():

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM scan_history
        ORDER BY id DESC
    """)

    scans = cursor.fetchall()

    connection.close()

    return scans


# Get dashboard statistics
def get_dashboard_stats():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    # Total scans
    cursor.execute("SELECT COUNT(*) FROM scan_history")
    total_scans = cursor.fetchone()[0]

    # Average security score
    cursor.execute(
        "SELECT AVG(security_score) FROM scan_history"
    )

    average_score = cursor.fetchone()[0]

    if average_score is None:
        average_score = 0
    else:
        average_score = round(average_score, 1)

    # Low Risk websites
    cursor.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk_level = ?",
        ("Low Risk",)
    )
    low_risk = cursor.fetchone()[0]

    # Medium Risk websites
    cursor.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk_level = ?",
        ("Medium Risk",)
    )
    medium_risk = cursor.fetchone()[0]

    # High Risk websites
    cursor.execute(
        "SELECT COUNT(*) FROM scan_history WHERE risk_level = ?",
        ("High Risk",)
    )
    high_risk = cursor.fetchone()[0]

    connection.close()

    return {
        "total_scans": total_scans,
        "average_score": average_score,
        "low_risk": low_risk,
        "medium_risk": medium_risk,
        "high_risk": high_risk
    }
