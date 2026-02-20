import streamlit as st
from datetime import date

st.set_page_config(page_title="Honeymoon Planner 💕", layout="centered")

st.title("💕 Dream Honeymoon Planner")
st.write("Plan your romantic getaway with us!")

# Couple Details
st.header("👫 Couple Details")
name1 = st.text_input("Partner 1 Name")
name2 = st.text_input("Partner 2 Name")

# Destination
st.header("🌍 Select Destination")
destination = st.selectbox(
    "Choose your honeymoon destination",
    ["Maldives 🏝️", "Switzerland ❄️", "Bali 🌴", "Goa 🌊", "Manali 🏔️"]
)

# Travel Dates
st.header("📅 Travel Dates")
start_date = st.date_input("Start Date", date.today())
end_date = st.date_input("End Date", date.today())

# Budget
st.header("💰 Budget")
budget = st.slider("Select your budget (INR)", 50000, 500000, 150000)

# Hotel Type
st.header("🏨 Hotel Preference")
hotel = st.radio(
    "Select Hotel Type",
    ["3 Star ⭐⭐⭐", "4 Star ⭐⭐⭐⭐", "5 Star Luxury ⭐⭐⭐⭐⭐"]
)

# Special Requests
st.header("🎁 Special Requests")
special = st.text_area("Any special surprise planning?")

# Booking Button
if st.button("Book Now 💖"):
    st.success("🎉 Booking Confirmed!")
    st.write(f"💕 {name1} & {name2}")
    st.write(f"🌍 Destination: {destination}")
    st.write(f"📅 From {start_date} to {end_date}")
    st.write(f"🏨 Hotel: {hotel}")
    st.write(f"💰 Budget: ₹{budget}")
    st.write("We will contact you soon!")

st.markdown("---")
st.caption("Made with ❤️ using Streamlit")