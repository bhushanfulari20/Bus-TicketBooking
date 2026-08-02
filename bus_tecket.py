import streamlit as st
from datetime import date, timedelta
import random
import string

st.set_page_config(page_title="Bus Ticket Booking", page_icon="🚌", layout="centered")

#--session state--
if "bookings" not in st.session_state:
    st.session_state.bookings = []

CITIES = ["pune","mumbai","nashik","dhule","jalgaon","shirpur"]

BUS_TYPES = {
    "Seater(Non-AC)": 400,
    "Seatre(AC)": 650,
    "Sleeper(Npn-AC)": 700,
    "Sleeper(AC)": 950,
}

def generate_prn():
    return "BUS"+"".join(random.choices(string.digits,k=6))

#--header--
st.title("🚌 Bus Ticket Booking")
st.caption("Fill in the details below to book your bus ticket.")

#--Bokking form--
with st.form("booking_form",clear_on_submit=False):
    st.subheader("Passenger Details")
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name*")
        age = st.number_input("Age*",min_value=1,max_value=120,step=1)
    with col2:
        gender = st.selectbox("Gender*",["Male","Female","Other"])
        phone = st.text_input("Phone Numeber*",max_chars=10,placeholder="10 digit mobile number")
        email = st.text_input("Email(optional)")

        st.subheader("Journey Details")
        col3, col4 = st.columns(2)
        with col3:
            source = st.selectbox("From*",CITIES,index=0)

        with col4:
            destinettion_option = [c for c in CITIES if c != source]
            destinettion = st.selectbox("To*",destinettion_option,index=0)

        travel_date = st.date_input(
            "Travel Date*",
            min_value=date.today(),
            max_value=date.today()+timedelta(days=90),
            value=date.today()+timedelta(days=1),
        )

        bus_type = st.radio("Bus Type*", list(BUS_TYPES.keys()),horizontal=True)
        seats = st.number_input("Number of Seats*",min_value=1,max_value=6,step=1)

        payment_mode = st.selectbox("Payment Mode*",["UPI","Credit/Debit card","Net banking","Cash"])

        submited = st.form_submit_button("Book Ticket",use_container_width=True)

#--handle submission--
if submited:
    errors = []
    if not name.strip():
        errors.append("Full name is required.")
    if not phone.strip() or not phone.isdigit() or len(phone) != 10:
        errors.append("Enter a valid 10-digit phone number.")
    if source == destinettion:
        errors.append("Source and Destination cannot be the same.")

    if errors:
        for e in errors:
            st.error(e)
    else:
        fare_per_seat = BUS_TYPES[bus_type]
        total_fare = fare_per_seat*seats
        prn = generate_prn()

        booking = {
            "PRN" : prn,
            "Name" : name,
            "Age" : age,
            "Gender" : gender,
            "Phone" : phone,
            "Email" : email,
            "From" : source,
            "To" : destinettion,
            "Date" : travel_date.strftime("%d-%b-%Y"),
            "Bus Type" : bus_type,
            "Seats" : seats,
            "Payment" : payment_mode,
            "Total Fare" : total_fare,
        }
        st.session_state.bookings.append(booking)

        st.success("☑️ Ticket booked successfully!")
        st.subheader("🎫 Booking Confirmation")
        c1, c2 = st.columns(2)

        with c1:
            st.write(f"**PRN:**{prn}")
            st.write(f"**Passenger:**{name}({age},{gender})")
            st.write(f"**Phone:**{phone}")
            st.write(f"**Route:**{source}->{destinettion}")

        with c2:
            st.write(f"**Date:**{travel_date.strftime("%d-%b-%Y")}")
            st.write(f"**Bus Type:**{bus_type}")
            st.write(f"**Seats:**{seats}")
            st.write(f"**Payment Mode:**{payment_mode}")
        st.info(f"💰 **Total Fare:₹{total_fare}**")

#-- Booking history --
if st.session_state.bookings:
    st.divider()
    st.subheader("📝 Booking History")
    st.dataframe(st.session_state.bookings,use_container_width=True)
