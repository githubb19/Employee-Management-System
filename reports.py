
from database import create_connection


def get_monthly_attendance_report(year, month):

    connection = create_connection()
    cursor = connection.cursor()

    try:
        query = """
        SELECT
            e.employee_id,
            e.name,
            COUNT(a.attendance_id) AS total_days,

            SUM(CASE WHEN a.status = 'Present' THEN 1 ELSE 0 END) AS present_days,

            SUM(CASE WHEN a.status = 'Absent' THEN 1 ELSE 0 END) AS absent_days,

            SUM(CASE WHEN a.status = 'Half Day' THEN 1 ELSE 0 END) AS half_days

        FROM employees e

        LEFT JOIN attendance a
        ON e.employee_id = a.employee_id
        AND YEAR(a.attendance_date) = %s
        AND MONTH(a.attendance_date) = %s

        GROUP BY e.employee_id, e.name

        ORDER BY e.employee_id
        """

        cursor.execute(query, (year, month))

        records = cursor.fetchall()

        return records

    finally:
        cursor.close()
        connection.close()


def get_dashboard_stats():

    connection = create_connection()
    cursor = connection.cursor()

    try:
        query = """
        SELECT
            (SELECT COUNT(*) FROM employees),
            (SELECT COUNT(*) FROM attendance
             WHERE attendance_date = CURDATE()
             AND status = 'Present'),
            (SELECT COUNT(*) FROM attendance
             WHERE attendance_date = CURDATE()
             AND status = 'Absent'),
            (SELECT COUNT(*) FROM leaves
             WHERE status = 'Pending')
        """

        cursor.execute(query)

        stats = cursor.fetchone()

        return stats

    finally:
        cursor.close()
        connection.close()
