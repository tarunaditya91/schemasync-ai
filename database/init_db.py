from database.connection import get_connection

def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workers (
            worker_id INTEGER PRIMARY KEY,
            eip_id TEXT,
            name TEXT NOT NULL,
            father_name TEXT,
            skill TEXT,
            aadhaar_number TEXT,
            vendor_description TEXT,
            vendor_name TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("Workers table created successfully!")