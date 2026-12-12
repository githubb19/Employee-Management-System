from database import create_connection


def apply_leave(employee_id, leave_type, start_date, end_date, reason):

    connection = create_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO leaves
    (employee_id, leave_type, start_date, end_date, reason)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (employee_id, leave_type, start_date, end_date, reason)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()


def view_leaves():

    connection = create_connection()
    cursor = connection.cursor()

    query = """
    SELECT
        l.leave_id,
        e.name,
        l.leave_type,
        l.start_date,
        l.end_date,
        l.reason,
        l.status
    FROM leaves l
    JOIN employees e
    ON l.employee_id = e.employee_id
    ORDER BY l.leave_id DESC
    """

    cursor.execute(query)
    records = cursor.fetchall()

    cursor.close()
    connection.close()

    return records


def update_leave_status(leave_id, status):

    connection = create_connection()
    cursor = connection.cursor()

    query = """
    UPDATE leaves
    SET status = %s
    WHERE leave_id = %s
    """

    cursor.execute(query, (status, leave_id))
    connection.commit()

    cursor.close()
    connection.close()