import streamlit as st
import geopy.distance

# The functions from your original script
def get_distance(location_1, location_2):
    """Calculates the distance in km between two lat/lon coordinates."""
    return geopy.distance.distance(location_1, location_2).km

def get_price_per_km(hour):
    """Determines price per km based on the booking hour."""
    if 8 < hour < 11:
        return 20
    elif 18 < hour < 21:
        return 15
    else:
        return 10

def get_final_price(pick_up_location, drop_location, booking_hour):
    """Calculates the final price of the ride."""
    distance = get_distance(pick_up_location, drop_location)
    price_per_km = get_price_per_km(booking_hour)
    return round(distance * price_per_km, 2)

# --- Streamlit UI ----
st.set_page_config(page_title="Uber Price Estimator", layout="wide")
st.title("Uber Ride Price Estimator 🚕")

st.markdown("""
Enter your pick-up and drop-off coordinates, along with the booking hour, to get an estimated ride price.
""")

col1, col2 = st.columns(2)

with col1:
    st.header("📍 Pick-up Location")
    pick_up_lat = st.number_input("Pickup Latitude", value=18.5204, format="%.4f")
    pick_up_lon = st.number_input("Pickup Longitude", value=73.8567, format="%.4f")

with col2:
    st.header("🏁 Drop-off Location")
    drop_lat = st.number_input("Drop Latitude", value=19.0760, format="%.4f")
    drop_lon = st.number_input("Drop Longitude", value=72.8777, format="%.4f")

st.header("🕰️ Booking Details")
booking_hour = st.slider("Booking Hour (24-hour format)", min_value=0, max_value=23, value=19)

if st.button("Calculate Price"):
    pick_up_location = (pick_up_lat, pick_up_lon)
    drop_location = (drop_lat, drop_lon)
    
    # Calculate and display results
    final_price = get_final_price(pick_up_location, drop_location, booking_hour)
    distance = get_distance(pick_up_location, drop_location)
    
    st.success(f"### Estimated Price: **₹{final_price:.2f}**")

    st.info(f"Distance: **{distance:.2f} km**")
