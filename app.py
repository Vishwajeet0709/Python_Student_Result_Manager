import streamlit as st
import ast
from pathlib import Path

# File setup
name = "Student.txt"
path = Path.cwd() / name

# Load data
def load_file():
    try:
        if path.exists():
            content = path.read_text().strip()
            return ast.literal_eval(content) if content else {}
        return {}
    except Exception:
        return {}

# Save data
def write_file(data):
    path.write_text(str(data))

# Session state init
if "stud" not in st.session_state:
    st.session_state.stud = load_file()

stud = st.session_state.stud

st.title("🎓 Student Result Manager")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Check Result", "Delete Student"]
)

# ---------------- ADD STUDENT ----------------
if menu == "Add Student":
    st.subheader("➕ Add Student")

    stud_id = st.number_input("Student ID", step=1)
    name = st.text_input("Student Name")
    marks = st.number_input("Marks", step=1, min_value=0, max_value=100)

    if st.button("Add Student"):
        if stud_id in stud:
            st.error("Student ID already exists!")
        else:
            stud[stud_id] = {"name": name.upper(), "marks": marks}
            write_file(stud)
            st.success("Student added successfully!")

# ---------------- VIEW STUDENTS ----------------
elif menu == "View Students":
    st.subheader("📋 All Students")

    if stud:
        st.table([
            {"ID": k, "Name": v["name"], "Marks": v["marks"]}
            for k, v in stud.items()
        ])
    else:
        st.info("No students found.")

# ---------------- CHECK RESULT ----------------
elif menu == "Check Result":
    st.subheader("📊 Check Result")

    stud_id = st.number_input("Enter Student ID", step=1)

    if st.button("Check"):
        if stud_id in stud:
            student = stud[stud_id]
            if student["marks"] > 40:
                st.success(f"{student['name']} is PASS 🎉")
            else:
                st.error(f"{student['name']} is FAIL ❌")
        else:
            st.warning("Student not found!")

# ---------------- DELETE STUDENT ----------------
elif menu == "Delete Student":
    st.subheader("🗑️ Delete Student")

    stud_id = st.number_input("Enter Student ID to delete", step=1)

    if st.button("Delete"):
        if stud_id in stud:
            removed = stud.pop(stud_id)
            write_file(stud)
            st.success(f"Deleted {removed['name']}")
        else:
            st.warning("Student not found!")