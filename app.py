
import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import date

from employee import add_employee, view_employees, delete_employee
from attendance import mark_attendance, view_attendance, filter_attendance
from leave import apply_leave, view_leaves, update_leave_status
from reports import get_monthly_attendance_report, get_dashboard_stats


st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

st.title("Employee Attendance & Leave Management System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Dashboard",
        "Add Employee",
        "View Employees",
        "Delete Employee",
        "Attendance",
        "Leave Management",
        "Reports"
    ]
)


# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    st.header("HR Dashboard")

    stats = get_dashboard_stats()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Employees", stats[0])
    col2.metric("Present Today", stats[1])
    col3.metric("Absent Today", stats[2])
    col4.metric("Pending Leaves", stats[3])


# ---------------- ADD EMPLOYEE ----------------

elif menu == "Add Employee":

    st.header("Add New Employee")

    with st.form("employee_form"):

        name = st.text_input("Employee Name")
        email = st.text_input("Email")
        department = st.text_input("Department")
        designation = st.text_input("Designation")
        joining_date = st.date_input("Joining Date")

        submit = st.form_submit_button("Add Employee")

        if submit:

            if name and email:

                try:
                    add_employee(
                        name,
                        email,
                        department,
                        designation,
                        joining_date
                    )

                    st.success("Employee Added Successfully!")

                except Exception as e:
                    st.error(f"Error: {e}")

            else:
                st.warning("Name and Email are required.")


# ---------------- VIEW EMPLOYEES ----------------

elif menu == "View Employees":

    st.header("Employee Records")

    records = view_employees()

    if records:

        columns = [
            "Employee ID",
            "Name",
            "Email",
            "Department",
            "Designation",
            "Joining Date"
        ]

        df = pd.DataFrame(records, columns=columns)

        st.dataframe(df, use_container_width=True)

    else:
        st.info("No employees found.")


# ---------------- DELETE EMPLOYEE ----------------

elif menu == "Delete Employee":

    st.header("Delete Employee")

    employees = view_employees()

    if employees:

        employee_options = {
            f"{emp[0]} - {emp[1]}": emp[0]
            for emp in employees
        }

        selected_employee = st.selectbox(
            "Select Employee",
            list(employee_options.keys())
        )

        employee_id = employee_options[selected_employee]

        if st.button("Delete Employee"):

            try:
                result = delete_employee(employee_id)

                if result:
                    st.success("Employee Deleted Successfully!")
                else:
                    st.warning(
                        "Employee cannot be deleted because attendance "
                        "or leave records exist, or employee was not found."
                    )

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.info("No employees available.")


# ---------------- ATTENDANCE ----------------

elif menu == "Attendance":

    st.header("Attendance Management")

    employees = view_employees()

    if employees:

        employee_options = {
            f"{emp[0]} - {emp[1]}": emp[0]
            for emp in employees
        }

        selected_employee = st.selectbox(
            "Select Employee",
            list(employee_options.keys())
        )

        employee_id = employee_options[selected_employee]

        attendance_date = st.date_input(
            "Attendance Date",
            value=date.today()
        )

        status = st.selectbox(
            "Attendance Status",
            ["Present", "Absent", "Half Day"]
        )

        if st.button("Mark Attendance"):

            try:
                mark_attendance(
                    employee_id,
                    attendance_date,
                    status
                )

                st.success("Attendance Marked Successfully!")

            except Exception as e:
                st.error(f"Error: {e}")

        st.divider()

        st.subheader("Attendance Records")

        filter_date = st.date_input(
            "Filter Attendance by Date",
            key="filter_attendance_date"
        )

        if st.button("Search Attendance"):

            try:
                filtered_records = filter_attendance(filter_date)

                if filtered_records:

                    columns = [
                        "Attendance ID",
                        "Employee Name",
                        "Attendance Date",
                        "Status"
                    ]

                    df = pd.DataFrame(
                        filtered_records,
                        columns=columns
                    )

                    st.dataframe(df, use_container_width=True)

                else:
                    st.info(
                        "No attendance records found for this date."
                    )

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.info("Please add an employee first.")


# ---------------- LEAVE MANAGEMENT ----------------

elif menu == "Leave Management":

    st.header("Leave Management")

    employees = view_employees()

    if employees:

        employee_options = {
            f"{emp[0]} - {emp[1]}": emp[0]
            for emp in employees
        }

        selected_employee = st.selectbox(
            "Select Employee",
            list(employee_options.keys())
        )

        employee_id = employee_options[selected_employee]

        st.subheader("Apply for Leave")

        leave_type = st.selectbox(
            "Leave Type",
            ["Casual Leave", "Sick Leave", "Earned Leave"]
        )

        start_date = st.date_input(
            "Start Date",
            key="leave_start_date"
        )

        end_date = st.date_input(
            "End Date",
            key="leave_end_date"
        )

        reason = st.text_area("Reason")

        if st.button("Apply Leave"):

            if end_date < start_date:
                st.error("End Date cannot be before Start Date.")

            elif reason.strip() == "":
                st.warning("Please enter a reason.")

            else:

                try:
                    apply_leave(
                        employee_id,
                        leave_type,
                        start_date,
                        end_date,
                        reason
                    )

                    st.success("Leave Applied Successfully!")

                except Exception as e:
                    st.error(f"Error: {e}")

    else:
        st.info("Please add an employee first.")

    st.divider()

    st.subheader("Leave Records")

    leave_records = view_leaves()

    if leave_records:

        columns = [
            "Leave ID",
            "Employee Name",
            "Leave Type",
            "Start Date",
            "End Date",
            "Reason",
            "Status"
        ]

        df = pd.DataFrame(leave_records, columns=columns)

        st.dataframe(df, use_container_width=True)

        st.subheader("HR Leave Approval")

        leave_options = {
            f"Leave ID: {record[0]} - {record[1]} - {record[6]}":
            record[0]
            for record in leave_records
        }

        selected_leave = st.selectbox(
            "Select Leave Request",
            list(leave_options.keys())
        )

        leave_id = leave_options[selected_leave]

        new_status = st.selectbox(
            "Update Leave Status",
            ["Approved", "Rejected"]
        )

        if st.button("Update Leave Status"):

            try:
                update_leave_status(leave_id, new_status)

                st.success("Leave Status Updated Successfully!")

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.info("No leave records found.")


# ---------------- REPORTS ----------------

elif menu == "Reports":

    st.header("Monthly Attendance Report")

    col1, col2 = st.columns(2)

    with col1:
        year = st.number_input(
            "Select Year",
            min_value=2020,
            max_value=2100,
            value=date.today().year
        )

    with col2:
        month = st.selectbox(
            "Select Month",
            list(range(1, 13)),
            index=date.today().month - 1
        )

    if st.button("Generate Report"):

        try:
            records = get_monthly_attendance_report(
                int(year),
                month
            )

            if records:

                columns = [
                    "Employee ID",
                    "Employee Name",
                    "Total Days",
                    "Present Days",
                    "Absent Days",
                    "Half Days"
                ]

                df = pd.DataFrame(records, columns=columns)

                st.dataframe(df, use_container_width=True)

                output = BytesIO()

                with pd.ExcelWriter(
                    output,
                    engine="openpyxl"
                ) as writer:

                    df.to_excel(
                        writer,
                        index=False,
                        sheet_name="Attendance Report"
                    )

                st.download_button(
                    label="Download Excel Report",
                    data=output.getvalue(),
                    file_name="monthly_attendance_report.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            else:
                st.info("No report records found.")

        except Exception as e:
            st.error(f"Error: {e}")
