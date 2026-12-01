from database.connection import get_connection

def seed_workers():
    connection = get_connection()
    cursor = connection.cursor()

    workers = [
        (1001, "EIP5001", "Arjun Kumar", "Ramesh Kumar",
         "Electrician", "DUMMY001", "Electrical Services", "ABC Contractors"),

        (1002, "EIP5002", "Rahul Reddy", "Rajesh Reddy",
         "Welder", "DUMMY002", "Welding Services", "XYZ Industries"),

        (1003, "EIP5003", "Ravi Sharma", "Mohan Sharma",
         "Carpenter", "DUMMY003", "Woodwork Services", "PQR Contractors"),

        (1004, "EIP5004", "Kiran Rao", "Krishna Rao",
         "Plumber", "DUMMY004", "Plumbing Services", "ABC Contractors"),

        (1005, "EIP5005", "Suresh Kumar", "Mahesh Kumar",
         "Technician", "DUMMY005", "Technical Services", "XYZ Industries")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO workers (
            worker_id,
            eip_id,
            name,
            father_name,
            skill,
            aadhaar_number,
            vendor_description,
            vendor_name
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, workers)

    connection.commit()
    connection.close()

    print("Worker data seeding completed successfully!")