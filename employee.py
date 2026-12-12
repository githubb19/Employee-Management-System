
from database import create_connection


def add_employee(name, email, department, designation, joining_date):

    connection = create_connection()
    cursor = connection.cursor()

    try:
        query = """
        INSERT INTO employees
        (name, email, department, designation, joining_date)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (name, email, department, designation, joining_date)

        cursor.execute(query, values)
        connection.commit()

    finally:
        cursor.close()
        connection.close()


def view_employees():

    connection = create_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("SELECT * FROM employees")

        records = cursor.fetchall()

        return records

    finally:
        cursor.close()
        connection.close()


def delete_employee(employee_id):

    connection = create_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT COUNT(*) FROM attendance WHERE employee_id = %s",
            (employee_id,)
        )

        attendance_count = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM leaves WHERE employee_id = %s",
            (employee_id,)
        )

        leave_count = cursor.fetchone()[0]

        if attendance_count > 0 or leave_count > 0:
            return False

        cursor.execute(
            "DELETE FROM employees WHERE employee_id = %s",
            (employee_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        cursor.close()
        connection.close()
