import streamlit as st
import pandas as pd
from datetime import date
import io

st.set_page_config(page_title="HCP Potential Survey Tracker", layout="wide")

st.title("🏥 HCP Potential Survey Entry Form")
st.write("Fill out the tracker fields below. Once complete, click **'Add to Tracker'** and export your data as an Excel file.")

# Initialize an empty list in session state to hold newly entered records
if 'survey_data' not in st.session_state:
    st.session_state.survey_data = []

# --- FORM DESIGN ---
with st.form("hcp_form", clear_on_submit=True):
    
    # Section 1: Administrative Details
    st.subheader("📋 Administrative Details")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        nse = st.text_input("NSE")
        abm = st.text_input("ABM")
    with col2:
        hcp_code = st.text_input("HCP Code")
        hcp_name = st.text_input("HCP Name")
    with col3:
        qualification = st.text_input("Qualification")
        specialization = st.text_input("Specialization")
    with col4:
        patch = st.text_input("Patch")
        city = st.text_input("City", value="Haldwani")

    # Section 2: Practice & Contact Details
    st.subheader("🏢 Practice & Contact Information")
    col5, col6, col7, col8 = st.columns(4)
    with col5:
        practice_type = st.selectbox("Type of Practice", ["Trade", "Hospital", "Dispensing", "Other"])
        hospital_name = st.text_input("Hospital Name (if applicable)")
    with col6:
        dr_type = st.selectbox("Dr Type", ["SA", "BR", "Regular visit"])
        pref_time = st.text_input("Preferred Day/Time")
    with col7:
        appointment = st.selectbox("Appointment / Direct Call", ["Appointment", "Direct Call"])
        fees = st.number_input("Consultation Fees", min_value=0, step=50)
    with col8:
        phone = st.text_input("Phone Number")
        email = st.text_input("Email ID")

    # Section 3: Important Dates & Traffic
    st.subheader("📅 Important Dates & Traffic")
    col9, col10, col11 = st.columns(3)
    with col9:
        dob = st.date_input("Date of Birth (DOB)", value=None, min_value=date(1940, 1, 1))
    with col10:
        doa = st.date_input("Date of Anniversary (DOA)", value=None, min_value=date(1940, 1, 1))
    with col11:
        daily_patients = st.number_input("~No. of daily patients", min_value=0, step=1)

    # Section 4: Chemists
    st.subheader("🧪 Nearby Chemists")
    col12, col13, col14 = st.columns(3)
    with col12: chemist1 = st.text_input("Nearby Chemist 1")
    with col13: chemist2 = st.text_input("Nearby Chemist 2")
    with col14: chemist3 = st.text_input("Nearby Chemist 3")

    st.markdown("---")

    # Section 5: Brand Outflow (Volume / Quantities per month)
    st.subheader("📦 Competitor Brand Monthly Off-take (Units)")
    
    brand_cols = st.columns(5)
    brands = [
        "Prohance", "Prohance D", "Prohance HP", "Ensure", "Ensure Plus", 
        "Ensure Diabetes", "Ensure HP", "B Protein", "D Protein", "Maxvida", 
        "Vidavance", "Maxvida HP", "Protinex", "Protinex diabetes", "Prohance Mom", 
        "Protinex Mother", "Pro PL", "Macprot", "Vivamom", "Myoinositol",
        "Other brand 1", "Other brand 2", "Other brand 3", "Other brand 4", "Other brand 5"
    ]
    
    brand_inputs = {}
    for i, brand in enumerate(brands):
        with brand_cols[i % 5]:
            brand_inputs[brand] = st.number_input(f"{brand}", min_value=0, step=1, key=f"brand_{i}")

    st.markdown("---")

    # Section 6: Mankind Potentials & Strategy
    st.subheader("🎯 Mankind Potentials & Action Strategy")
    col15, col16, col17 = st.columns(3)
    with col15:
        ho_pro = st.number_input("Health OK Pro Potential", min_value=0)
        ho_pro_plus = st.number_input("Health OK Pro Plus Potential", min_value=0)
        ho_d = st.number_input("Health OK D Potential", min_value=0)
    with col16:
        ho_hp = st.number_input("Health OK HP Potential", min_value=0)
        ho_mom = st.number_input("Health OK Mom Potential", min_value=0)
        ho_slim = st.number_input("Health OK Slim Potential", min_value=0)
    with col17:
        ho_fem = st.number_input("Health OK FEM CARE Potential", min_value=0)
        action_plan = st.text_area("Action Plan")
        div_poten = st.number_input("my div poten (Value)", min_value=0)

    # Submit form button
    submitted = st.form_submit_button("➕ Add Record to Tracker")
    
    if submitted:
        # Auto-calculate totals
        total_category_offtake = sum(brand_inputs.values())
        total_mankind_potential = ho_pro + ho_pro_plus + ho_d + ho_hp + ho_mom + ho_slim + ho_fem
        
        # Structure matching exactly with row index headers
        record = {
            "S.No": len(st.session_state.survey_data) + 1,
            "NSE": nse, "ABM": abm, "HCP Code": hcp_code, "HCP Name": hcp_name,
            "Qualification": qualification, "Specialization": specialization,
            "Type of Practice(Trade/Hospital/Dispensing)": practice_type,
            "Hospital Name": hospital_name, "Dr Type(SA/BR/Regular visit)": dr_type,
            "Patch": patch, "City": city, "Prefered day/time": pref_time,
            "Appointment/Direct Call": appointment, "Nearby chemist1": chemist1,
            "Nearby chemist2": chemist2, "Nearby chemist3": chemist3,
            "Consultation Fees": fees, "Phone": phone, "Email": email,
            "DOB": str(dob) if dob else "", "DOA": str(doa) if doa else "",
            "~No. of daily patients": daily_patients,
            **brand_inputs,
            "Total Category offtake/month": total_category_offtake,
            "Health OK Pro Potential": ho_pro, "Health OK Pro Plus Potential": ho_pro_plus,
            "Health OK D Potential": ho_d, "Health OK HP Potential": ho_hp,
            "Health OK Mom Potential": ho_mom, "Health OK Slim Potential": ho_slim,
            "Health OK FEM CARE Potential": ho_fem,
            "Total Mankind Potential": total_mankind_potential,
            "Action Plan": action_plan, "my div poten (Value)": div_poten
        }
        st.session_state.survey_data.append(record)
        st.success(f"Successfully added record for {hcp_name}!")

# --- DATA TABLE & EXPORT ---
if st.session_state.survey_data:
    st.markdown("---")
    st.subheader("📊 Preview Entered Entries")
    df_preview = pd.DataFrame(st.session_state.survey_data)
    st.dataframe(df_preview)
    
    # Export layout mirroring the exact sheet formatting requirements
    def convert_df_to_excel(df_data):
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            # Recreate identical 3-row structured format
            # Row 0 Banner layout
            row0 = ["HCP Survey Tracker Activus"] + [""] * 47 + ["Q2 Goal"] + [""] * 9
            # Row 1 Zeroes indicators matching template layout
            row1 = [""] * 23 + [0] * 25 + [0] * 10 + [""]
            # Row 2 Headers
            row2 = list(df_data.columns)
            
            # Combine into an export matrix frame
            matrix = [row0, row1, row2] + df_data.values.tolist()
            final_df = pd.DataFrame(matrix)
            
            # Write out raw to ensure compatibility back with tracking spreadsheets
            final_df.to_excel(writer, sheet_name="Haldwani", index=False, header=False)
        return output.getvalue()

    excel_data = convert_df_to_excel(df_preview)
    
    st.download_button(
        label="📥 Download Excel Tracker File",
        data=excel_data,
        file_name="Haldwani_HCP_Potential_Updated.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
else:
    st.info("No entries added yet. Submit the form above to populate data matrix.")