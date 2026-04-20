from db import get_connection

def student_login():
    email = input("Enter email: ")
    password = input("Enter password: ")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE email=%s AND password=%s",
                   (email, password))
    result = cursor.fetchone()
    conn.close()

    if result:
        return result[0]  # student_id
    else:
        return None

def view_profile(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE student_id=%s", (student_id,))
    result = cursor.fetchone()
    conn.close()

    print("\n--- Your Profile ---")
    print("ID:", result[0])
    print("Name:", result[1])
    print("Email:", result[2])

def apply_placement(student_id):
    company = input("Enter company name to apply: ")

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO placements (student_id, company, status) VALUES (%s, %s, %s)",
        (student_id, company, "Applied")
    )
    conn.commit()
    conn.close()

    print("Applied successfully!")
