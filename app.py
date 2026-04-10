import streamlit as st
import pandas as pd
import os

# Page ki settings aur Title
st.set_page_config(page_title="School Admission Form", layout="centered")

# --- HEADER SECTION (School Name & Logo) ---
# School ka logo 'logo.png' naam se folder mein rakhein
if os.path.exists("logo.png"):
    st.image("logo.png", width=100)

st.title("Shree Sandipani International School")
st.subheader("Student Admission Entry Form")
st.divider()

# --- FORM SECTION ---
with st.form("admission_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        s_name = st.text_input("Student's Name*")
        f_name = st.text_input("Father's Name*")
        m_name = st.text_input("Mother's Name*")
        dob = st.date_input("Date of Birth")
    
    with col2:
        curr_class = st.text_input("Current Class")
        req_class = st.selectbox("Required Class", ["Nursery", "KG-1", "KG-2"] + [str(i) for i in range(1, 13)])
        aadhar = st.text_input("Student's Aadhar No.")
        mobile = st.text_input("Mobile No.")
        
    address = st.text_area("Full Address")
    
    submit_button = st.form_submit_button("Submit Entry")

# --- DATA SAVING LOGIC ---
if submit_button:
    if s_name and f_name and mobile: # Basic validation
        # Data ko dictionary mein convert karna
        new_data = {
            "Student Name": s_name,
            "Father Name": f_name,
            "Mother Name": m_name,
            "DOB": str(dob),
            "Current Class": curr_class,
            "Required Class": req_class,
            "Aadhar No": aadhar,
            "Mobile": mobile,
            "Address": address
        }
        
        df = pd.DataFrame([new_data])
        
        # CSV file mein save karna (Agar file nahi hai toh nayi banegi)
        file_path = "school_entries.csv"
        if not os.path.isfile(file_path):
            df.to_csv(file_path, index=False)
        else:
            df.to_csv(file_path, mode='a', header=False, index=False)
            
        st.success(f"Danyawad! {s_name} ka data surakshit save ho gaya hai.")
    else:
        st.error("Kripya zaruri fields (Name, Father's Name, Mobile) bharein.")

# --- ADMIN VIEW (Sirf aapko dikhega) ---
if st.checkbox("Show Saved Data (Admin Only)"):
    if os.path.exists("school_entries.csv"):
        data = pd.read_csv("school_entries.csv")
        st.write(data)
        # Excel download button
        st.download_button("Download Excel File", data.to_csv().encode('utf-8'), "students_data.csv", "text/csv")
    else:
        st.info("Abhi tak koi data save nahi hua hai.")
