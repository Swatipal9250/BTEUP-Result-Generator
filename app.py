import streamlit as st
import base64

st.set_page_config(
    page_title="BTEUP Result Generator",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 BTEUP Result Generator")
st.write("Generate your BTEUP Result Link in one click.")

st.divider()

# Enrollment Number
enrollment = st.text_input(
    "Enrollment Number",
    placeholder="E24273835500050"
)

# Date of Birth
dob = st.text_input(
    "Date of Birth (DD/MM/YYYY)",
    placeholder="01/07/2007"
)

if st.button("Generate Result Link"):

    if enrollment == "" or dob == "":
        st.error("❌ Please fill all fields")

    else:

        # Base64 Encode
        id1 = base64.b64encode(enrollment.encode()).decode()
        id2 = base64.b64encode(dob.encode()).decode()

        # Direct Result URL
        result_link = (
            f"https://result.bteexam.com/even/main/CS_RESULT.aspx?"
            f"id={id1}&id2={id2}"
        )

        st.success("✅ Result Link Generated Successfully")

        st.write("Generated Link:")

        st.code(result_link)

        st.link_button("🔗 Open Result", result_link)
