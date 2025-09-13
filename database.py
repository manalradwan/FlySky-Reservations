import sqlite3

DB_NAME = "flights.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    sql = """
    CREATE TABLE IF NOT EXISTS reservations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        flight_number TEXT,
        departure TEXT,
        destination TEXT,
        date TEXT,
        seat_number TEXT
    );
    """
    conn = get_connection()
    conn.execute(sql)
    conn.commit()
    conn.close()


def create_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?, ?, ?, ?, ?, ?)",
        (name, flight_number, departure, destination, date, seat_number)
    )
    conn.commit()
    last_id = cur.lastrowid
    conn.close()
    return last_id


def get_all_reservations():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows


def get_reservation(res_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations WHERE id = ?", (res_id,))
    row = cur.fetchone()
    conn.close()
    return row


def update_reservation(res_id, name, flight_number, departure, destination, date, seat_number):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""UPDATE reservations
                   SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
                   WHERE id=?""",
                (name, flight_number, departure, destination, date, seat_number, res_id))
    conn.commit()
    conn.close()


def delete_reservation(res_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM reservations WHERE id = ?", (res_id,))
    conn.commit()
    conn.close()
