from turtle import color

import streamlit as st
import pandas as pd
import time

st.title("Student Management System")

# Step 1: Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []


# Step 2: Student registration form
st.subheader("Add Student")
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"

with st.form("student_form", clear_on_submit=True):
    rollno = st.number_input("Roll Number", min_value=1, step=1)
    name = st.text_input("Student Name")
    mark = st.number_input("Mark", min_value=0, max_value=100)

    submitted = st.form_submit_button("Add Student")
    message = st.empty()

    if submitted:
        if not name.strip():
            message.error("Student name cannot be empty.")
            time.sleep(1)
            message.empty()

        elif any(
            student["RollNo"] == rollno
            for student in st.session_state.students
        ):
            message.error("Roll number already exists.")
            time.sleep(1)
            message.empty()

        else:
            #calculate grade
            grade = get_grade(mark)
            student = {
                "RollNo": rollno,
                "Name": name.strip(),
                "Mark": mark,
                "Grade":grade
            }

            st.session_state.students.append(student)
            message.success("Student added successfully!")
            time.sleep(1)
            message.empty()

# Step 3: Display students
st.subheader("Student Details")

if st.session_state.students:
    df = pd.DataFrame(st.session_state.students)

    # Display student table
    st.dataframe(
    df,
    hide_index=False,
    width="stretch",
    column_config={
        "RollNo": st.column_config.NumberColumn(
            "RollNo", alignment="center"
        ),
        "Name": st.column_config.TextColumn(
            "Name", alignment="center"
        ),
        "Mark": st.column_config.NumberColumn(
            "Mark", alignment="center"
        ),
        "Grade": st.column_config.TextColumn(
            "Grade", alignment="center"
        )
    }
)

    # Calculate metrics
    highest = df["Mark"].max()
    lowest = df["Mark"].min()
    average = df["Mark"].mean()

    # Display metrics in 3 columns
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Highest Mark", highest)

    with col2:
        st.metric("Lowest Mark", lowest)

    with col3:
        st.metric("Average Mark", f"{average:.2f}")

else:
    st.info("No students available.")
