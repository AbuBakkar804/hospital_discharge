import sys
import os
import streamlit as st
from datetime import datetime


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from modules.qr_generator import generate_qr
from modules.pdf_template import generate_pdf
from modules.logger import setup_logger
# from modules.nlp_summary import generate_summary
import logging

setup_logger()

st.set_page_config(page_title="Discharge Summary Generator", layout="centered")

st.title("📝 Discharge Summary Generator")

# Input Fields (without st.form)
st.header("👤 Patient Information")
name = st.text_input("Patient Name")
patient_id = st.text_input("Patient ID")

age = st.text_input("Age (e.g., 30, 45)")
age_error = False
if age and (not age.isdigit() or int(age) > 130):
    st.error("❌ Age must be a number not greater than 130.")
    age_error = True

contact = st.text_input("Patient Contact")
contact_error = False
if contact and (not contact.isdigit() or not (10 <= len(contact) <= 15)):
    st.error("❌ Contact must be 10–15 digits and numeric only.")
    contact_error = True

gender = st.selectbox("Gender", ["Male", "Female", "Other"])

st.header("🏥 Hospital Info")
hospital_address = st.text_input("Hospital Address", value="123 Main Street, City")
hospital_phone = st.text_input("Hospital Phone")
hospital_phone_error = False
if hospital_phone and (not hospital_phone.isdigit() or not (10 <= len(hospital_phone) <= 15)):
    st.error("❌ Hospital Phone must be 10–15 digits and numeric only.")
    hospital_phone_error = True
today_str = datetime.today().strftime('%d-%m-%Y')
admission_date = st.text_input("Admission Date (DD-MM-YYYY)", value=today_str)

discharge_date = st.text_input("Discharge Date (DD-MM-YYYY)")

st.header("🩺 Diagnosis and Findings")
diagnosis = st.text_area("Reason for Admission")
raw_notes = st.text_area("Clinical Findings")

st.header("🔬 Investigations")
lab_test_details = st.text_area("Investigations (Test, Result, Date - one per line)")
investigations = [i.strip().split(",") for i in lab_test_details.strip().split("\n") if i]

st.header("💊 Treatment and Procedures")
treatment_given = st.text_area("Treatment Given")
procedures = st.text_area("Procedures/Surgeries Performed")

st.header("💉 Medications")
meds_input = st.text_area("Medications (Name, Dosage, Frequency, Duration - one per line)")
meds_list = [m.strip().split(",") for m in meds_input.strip().split("\n") if m]

st.header("📅 Follow-Up Details")
followup_date = st.text_input("Follow-Up Date")
followup_department = st.text_input("Follow-Up Department")
followup_doctor = st.text_input("Follow-Up Doctor")
precautions = st.text_area("Precautions")

st.header("🖊️ Final Notes and Doctor")
additional_notes = st.text_area("Additional Notes")
doctor = st.text_input("Doctor's Name")
doctor_department = st.text_input("Doctor's Department")

# ✅ Submit Button
submitted = st.button("✅ Generate Discharge Summary")


# ✅ Final Submission Logic (only if no errors)
if submitted:
        # Admission Date validation
    try:
        parsed_admission = datetime.strptime(admission_date, "%d-%m-%Y")
        if parsed_admission.date() != datetime.today().date():
            st.error(f"❌ Admission date must be current date ({today_str}).")
    except ValueError:
        st.error("❌ Please enter a valid Admission Date in DD-MM-YYYY format.")

    if age_error or contact_error or hospital_phone_error:
        st.warning("⚠️ Please correct the errors above before generating the summary.")
    else:
        patient_data = {
            "hospital_address": hospital_address,
            "hospital_phone": hospital_phone,
            "patient_id": patient_id,
            "name": name,
            "age": age,
            "gender": gender,
            "contact": contact,
            "admission_date": admission_date,
            "discharge_date": discharge_date,
            "reason_for_admission": diagnosis,
            "clinical_findings": raw_notes,
            "investigations_table": investigations,
            "treatment_given": treatment_given,
            "procedures": procedures,
            "medications_table": meds_list,
            "followup_date": followup_date,
            "followup_department": followup_department,
            "followup_doctor": followup_doctor,
            "precautions": precautions,
            "additional_notes": additional_notes,
            "doctor_name": doctor,
            "department": doctor_department
        }

        pdf_path = generate_pdf(patient_data, qr_path="assets/qr_code.png")

        if os.path.exists(pdf_path):
            with open(pdf_path, "rb") as f:
                st.success("✅ Discharge Summary generated successfully!")
                st.download_button("📄 Download Summary PDF", f, file_name="discharge_summary.pdf")
