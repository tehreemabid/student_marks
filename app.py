import streamlit as st

# 1. Page settings
st.set_page_config(page_title="Student Marks Calculator", page_icon="🎓")

# 2. Heading
st.title("🎓 Student Marks Calculator")
st.write("Enter the student's name and marks, then click **Calculate Result**.")
st.divider()

# 3. Student name
name = st.text_input("Student Name", placeholder="Type the name here")

# 4. Marks for 5 subjects
st.subheader("📚 Subject Marks (out of 100)")

col1, col2 = st.columns(2)

with col1:
    english = st.number_input("English", min_value=0, max_value=100, step=1)
    math = st.number_input("Mathematics", min_value=0, max_value=100, step=1)
    science = st.number_input("Science", min_value=0, max_value=100, step=1)

with col2:
    urdu = st.number_input("Urdu", min_value=0, max_value=100, step=1)
    computer = st.number_input("Computer", min_value=0, max_value=100, step=1)

# 5. Button
if st.button("Calculate Result", type="primary"):

    # 6. Check that a name was entered
    if name.strip() == "":
        st.warning("Please enter the student's name.")

    else:
        # 7. Calculations
        total = english + math + science + urdu + computer
        percentage = (total / 500) * 100

        # 8. Find the grade
        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        # 9. Show the result
        st.divider()
        st.subheader("📋 Result for " + name.strip())

        box1, box2, box3 = st.columns(3)
        box1.metric("Total Marks", f"{total} / 500")
        box2.metric("Percentage", f"{percentage:.2f}%")
        box3.metric("Grade", grade)

        st.progress(int(percentage))

        # 10. Show a message
        if grade == "F":
            st.error("Keep practising. You can do better next time! 💪")
        else:
            st.success("Congratulations, you passed! 🎉")
