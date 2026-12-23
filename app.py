# ---------------------------------------------------------
# CAR RENTAL MANAGEMENT SYSTEM
# FRONTEND DEVELOPMENT USING STREAMLIT
# ---------------------------------------------------------

import streamlit as st
import requests
import pandas as pd


# ---------------------------------------------------------
# 1. BACKEND API URL
# ---------------------------------------------------------

API_URL = "https://car-rental-management-5sgi.onrender.com"


# ---------------------------------------------------------
# 2. DROPDOWN OPTIONS
# ---------------------------------------------------------

FUEL_TYPES = ["Petrol", "Diesel", "Electric", "Hybrid", "CNG"]

TRANSMISSIONS = ["Manual", "Automatic"]

AVAILABILITY = [
    "Available",
    "Rented Out",
    "Under Maintenance"
]

COLORS = [
    "White",
    "Black",
    "Silver",
    "Red",
    "Blue",
    "Grey",
    "Other"
]


# ---------------------------------------------------------
# 3. PAGE CONFIGURATION
# ---------------------------------------------------------

st.set_page_config(
    page_title="SpeedRent - Car Rental System",
    page_icon="🚗",
    layout="wide"
)


# ---------------------------------------------------------
# 4. COMMON FUNCTIONS
# ---------------------------------------------------------

# Display API error messages
def show_api_error(response):

    try:
        message = response.json().get("message", response.text)

    except ValueError:
        message = response.text

    st.error(message)


# Display car records in a table
def display_cars(car_data):

    if isinstance(car_data, list) and len(car_data) > 0:

        df = pd.DataFrame(car_data)

        st.dataframe(
            df,
            use_container_width=True
        )

    elif isinstance(car_data, dict) and "car_id" in car_data:

        st.json(car_data)

    else:

        if isinstance(car_data, dict):
            st.warning(
                car_data.get("message", "No cars found.")
            )
        else:
            st.warning("No cars found.")


# ---------------------------------------------------------
# 5. CAR DETAILS INPUT FORM
# ---------------------------------------------------------

def car_form(prefix):

    col1, col2 = st.columns(2)

    with col1:

        brand = st.text_input(
            "Brand",
            key=f"{prefix}_brand"
        )

        model = st.text_input(
            "Model",
            key=f"{prefix}_model"
        )

        year = st.number_input(
            "Year",
            min_value=1900,
            max_value=2100,
            value=2024,
            step=1,
            key=f"{prefix}_year"
        )

        fuel_type = st.selectbox(
            "Fuel Type",
            FUEL_TYPES,
            key=f"{prefix}_fuel"
        )

        transmission = st.selectbox(
            "Transmission",
            TRANSMISSIONS,
            key=f"{prefix}_transmission"
        )

    with col2:

        rental_price = st.number_input(
            "Rental Price Per Day (₹)",
            min_value=0,
            value=1500,
            step=100,
            key=f"{prefix}_price"
        )

        availability = st.selectbox(
            "Availability",
            AVAILABILITY,
            key=f"{prefix}_availability"
        )

        color = st.selectbox(
            "Color",
            COLORS,
            key=f"{prefix}_color"
        )

        seating_capacity = st.number_input(
            "Seating Capacity",
            min_value=1,
            max_value=20,
            value=5,
            step=1,
            key=f"{prefix}_seats"
        )

    # Return all car details as a dictionary
    return {

        "brand": brand.strip(),

        "model": model.strip(),

        "year": int(year),

        "fuel_type": fuel_type,

        "transmission": transmission,

        "rental_price": int(rental_price),

        "availability": availability,

        "color": color,

        "seating_capacity": int(seating_capacity)

    }


# ---------------------------------------------------------
# 6. APPLICATION TITLE
# ---------------------------------------------------------

st.title("🚗 SpeedRent - Car Rental Management System")

st.write(
    "Welcome to SpeedRent! "
    "Manage your car fleet easily using this application."
)

st.divider()


# ---------------------------------------------------------
# 7. SIDEBAR NAVIGATION
# ---------------------------------------------------------

st.sidebar.title("🚘 Navigation")

page = st.sidebar.radio(

    "Select a Page",

    [
        "🏠 Home",
        "📋 View All Cars",
        "🔍 Search Car by ID",
        "🔎 Filter Cars",
        "➕ Add New Car",
        "✏️ Update Car",
        "🗑️ Delete Car"
    ]

)


# =========================================================
# PAGE 1 - HOME
# =========================================================

if page == "🏠 Home":

    st.header("Welcome to SpeedRent!")

    st.write(
        """
        Car Rental Management System is a simple application
        that helps staff manage vehicle records.

        Using this application, you can:

        - View all cars
        - Search cars using Car ID
        - Filter cars by different criteria
        - Add new cars
        - Update existing car details
        - Delete cars
        - Track car availability
        """
    )

    st.subheader("Backend Connection Status")

    try:

        response = requests.get(
            API_URL + "/",
            timeout=5
        )

        if response.status_code == 200:

            st.success("Backend is connected successfully!")

            st.write(response.json()["message"])

        else:

            st.error("Backend connection failed.")

    except requests.exceptions.RequestException:

        st.error(
            "Backend is offline. Please start the FastAPI server."
        )

    st.info(
        "Select any page from the sidebar to manage your cars."
    )


# =========================================================
# PAGE 2 - VIEW ALL CARS
# =========================================================

elif page == "📋 View All Cars":

    st.header("📋 View All Cars")

    if st.button("Load All Cars"):

        try:

            response = requests.get(
                API_URL + "/cars",
                timeout=5
            )

            if response.status_code == 200:

                data = response.json()

                if isinstance(data, list):

                    st.metric(
                        "Total Number of Cars",
                        len(data)
                    )

                    if len(data) > 0:

                        display_cars(data)

                    else:

                        st.warning("No cars are available.")

                else:

                    st.warning(
                        data.get("message", "No cars available.")
                    )

            else:

                show_api_error(response)

        except requests.exceptions.RequestException as error:

            st.error(f"Backend connection error: {error}")


# =========================================================
# PAGE 3 - SEARCH CAR BY ID
# =========================================================

elif page == "🔍 Search Car by ID":

    st.header("🔍 Search Car by ID")

    car_id = st.number_input(
        "Enter Car ID",
        min_value=1,
        step=1
    )

    if st.button("Search Car"):

        try:

            response = requests.get(
                f"{API_URL}/cars/{int(car_id)}",
                timeout=5
            )

            if response.status_code == 200:

                st.success("Car found successfully!")

                st.json(response.json())

            else:

                show_api_error(response)

        except requests.exceptions.RequestException as error:

            st.error(f"Backend connection error: {error}")


# =========================================================
# PAGE 4 - FILTER CARS
# =========================================================

elif page == "🔎 Filter Cars":

    st.header("🔎 Filter Cars")

    brand = st.text_input(
        "Enter Brand Name (Optional)"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        fuel = st.selectbox(
            "Fuel Type",
            ["All"] + FUEL_TYPES
        )

    with col2:

        transmission = st.selectbox(
            "Transmission",
            ["All"] + TRANSMISSIONS
        )

    with col3:

        availability = st.selectbox(
            "Availability",
            ["All"] + AVAILABILITY
        )

    if st.button("Apply Filters"):

        # Create query parameter dictionary
        params = {}

        if brand.strip():

            params["brand"] = brand.strip()

        if fuel != "All":

            params["fuel_type"] = fuel

        if transmission != "All":

            params["transmission"] = transmission

        if availability != "All":

            params["availability"] = availability

        try:

            response = requests.get(
                API_URL + "/cars/filter",
                params=params,
                timeout=5
            )

            if response.status_code == 200:

                data = response.json()

                if isinstance(data, list):

                    st.info(
                        f"Total Matching Cars: {len(data)}"
                    )

                    display_cars(data)

                else:

                    st.warning(
                        data.get("message", "No matching cars found.")
                    )

            else:

                show_api_error(response)

        except requests.exceptions.RequestException as error:

            st.error(f"Backend connection error: {error}")


# =========================================================
# PAGE 5 - ADD NEW CAR
# =========================================================

elif page == "➕ Add New Car":

    st.header("➕ Add New Car")

    with st.form("add_car_form"):

        car_id = st.number_input(
            "Car ID",
            min_value=1,
            step=1
        )

        details = car_form("add")

        submitted = st.form_submit_button(
            "Add Car"
        )

    if submitted:

        if not details["brand"] or not details["model"]:

            st.error("Brand and Model fields are required.")

        else:

            car_data = {

                "car_id": int(car_id),

                **details

            }

            try:

                response = requests.post(
                    API_URL + "/cars",
                    json=car_data,
                    timeout=5
                )

                if response.status_code == 200:

                    result = response.json()

                    st.success(result["message"])

                    st.subheader("Added Car Details")

                    st.json(result["car"])

                else:

                    show_api_error(response)

            except requests.exceptions.RequestException as error:

                st.error(f"Backend connection error: {error}")


# =========================================================
# PAGE 6 - UPDATE CAR
# =========================================================

elif page == "✏️ Update Car":

    st.header("✏️ Update Car Details")

    with st.form("update_car_form"):

        car_id = st.number_input(
            "Enter Car ID to Update",
            min_value=1,
            step=1
        )

        details = car_form("update")

        submitted = st.form_submit_button(
            "Update Car"
        )

    if submitted:

        if not details["brand"] or not details["model"]:

            st.error("Brand and Model fields are required.")

        else:

            try:

                response = requests.put(
                    f"{API_URL}/cars/{int(car_id)}",
                    json=details,
                    timeout=5
                )

                if response.status_code == 200:

                    result = response.json()

                    st.success(result["message"])

                    st.subheader("Updated Car Details")

                    st.json(result["car"])

                else:

                    show_api_error(response)

            except requests.exceptions.RequestException as error:

                st.error(f"Backend connection error: {error}")


# =========================================================
# PAGE 7 - DELETE CAR
# =========================================================

elif page == "🗑️ Delete Car":

    st.header("🗑️ Delete Car")

    car_id = st.number_input(
        "Enter Car ID to Delete",
        min_value=1,
        step=1
    )

    st.warning(
        "Warning: Deleting a car will permanently remove "
        "its record from the current car list."
    )

    confirm = st.checkbox(
        "I confirm that I want to delete this car."
    )

    if st.button(
        "Delete Car",
        disabled=not confirm
    ):

        try:

            response = requests.delete(
                f"{API_URL}/cars/{int(car_id)}",
                timeout=5
            )

            if response.status_code == 200:

                result = response.json()

                st.success(result["message"])

                st.subheader("Deleted Car Details")

                st.json(result["car"])

            else:

                show_api_error(response)

        except requests.exceptions.RequestException as error:

            st.error(f"Backend connection error: {error}")


# ---------------------------------------------------------
# END OF FRONTEND CODE
# ---------------------------------------------------------
