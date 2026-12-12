
from database import create_connection


def mark_attendance(employee_id, attendance_date, status):

    connection = create_connection()
    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO attendance
        (employee_id, attendance_date, status)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE status = %s
        """

        values = (
            employee_id,
            attendance_date,
            status,
            status
        )

        cursor.execute(query, values)
        connection.commit()

    finally:
        cursor.close()
        connection.close()


def view_attendance():

    connection = create_connection()
    cursor = connection.cursor()

    try:
        query = """
        SELECT
            a.attendance_id,
            e.name,
            a.attendance_date,
            a.status
        FROM attendance a
        JOIN employees e
        ON a.employee_id = e.employee_id
        ORDER BY a.attendance_date DESC
        """

        cursor.execute(query)
        records = cursor.fetchall()

        return records

    finally:
        cursor.close()
        connection.close()


def filter_attendance(attendance_date):

    connection = create_connection()
    cursor = connection.cursor()

    try:
        query = """
        SELECT
            a.attendance_id,
            e.name,
            a.attendance_date,
            a.status
        FROM attendance a
        JOIN employees e
        ON a.employee_id = e.employee_id
        WHERE a.attendance_date = %s
        ORDER BY e.name
        """

        cursor.execute(query, (attendance_date,))
        records = cursor.fetchall()

        return records

    finally:
        cursor.close()
        connection.close()
