# ---------------------------------------------------------
# CAR RENTAL MANAGEMENT SYSTEM
# BACKEND DEVELOPMENT USING FASTAPI
# ---------------------------------------------------------

from fastapi import FastAPI, Query, Path, Body
from fastapi.responses import JSONResponse

# ---------------------------------------------------------
# 1. CREATE FASTAPI APPLICATION
# ---------------------------------------------------------

app = FastAPI(
    title="Car Rental Management API",
    description="API for managing cars in the SpeedRent Car Rental System",
    version="1.0.0"
)


# ---------------------------------------------------------
# 2. CREATE CAR LIST WITH SAMPLE DATA
# ---------------------------------------------------------

cars = [

    {
        "car_id": 1,
        "brand": "Toyota",
        "model": "Innova",
        "year": 2022,
        "fuel_type": "Petrol",
        "transmission": "Automatic",
        "rental_price": 2500,
        "availability": "Available",
        "color": "White",
        "seating_capacity": 7
    },

    {
        "car_id": 2,
        "brand": "Honda",
        "model": "City",
        "year": 2021,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "rental_price": 1800,
        "availability": "Rented Out",
        "color": "Silver",
        "seating_capacity": 5
    },

    {
        "car_id": 3,
        "brand": "Hyundai",
        "model": "Creta",
        "year": 2023,
        "fuel_type": "Diesel",
        "transmission": "Automatic",
        "rental_price": 2200,
        "availability": "Available",
        "color": "Black",
        "seating_capacity": 5
    },

    {
        "car_id": 4,
        "brand": "Maruti",
        "model": "Swift",
        "year": 2020,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "rental_price": 1200,
        "availability": "Available",
        "color": "Red",
        "seating_capacity": 5
    },

    {
        "car_id": 5,
        "brand": "Tata",
        "model": "Nexon EV",
        "year": 2023,
        "fuel_type": "Electric",
        "transmission": "Automatic",
        "rental_price": 3000,
        "availability": "Under Maintenance",
        "color": "Blue",
        "seating_capacity": 5
    },

    {
        "car_id": 6,
        "brand": "Kia",
        "model": "Carnival",
        "year": 2022,
        "fuel_type": "Diesel",
        "transmission": "Automatic",
        "rental_price": 4500,
        "availability": "Available",
        "color": "Grey",
        "seating_capacity": 8
    }

]


# ---------------------------------------------------------
# 3. HOME ROUTE - CHECK API STATUS
# ---------------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Car Rental Management API is running!"
    }


# ---------------------------------------------------------
# 4. GET ALL CARS
# ---------------------------------------------------------

@app.get("/cars")
def get_all_cars():

    if len(cars) == 0:

        return {
            "message": "No cars are available."
        }

    return cars


# ---------------------------------------------------------
# 5. FILTER CARS USING QUERY PARAMETERS
# ---------------------------------------------------------

@app.get("/cars/filter")
def filter_cars(

    brand: str = Query(default=None),

    fuel_type: str = Query(default=None),

    transmission: str = Query(default=None),

    availability: str = Query(default=None)

):

    filtered_cars = []

    for car in cars:

        # Filter by brand
        if brand and brand.lower() not in car["brand"].lower():
            continue

        # Filter by fuel type
        if fuel_type and fuel_type.lower() != car["fuel_type"].lower():
            continue

        # Filter by transmission
        if transmission and transmission.lower() != car["transmission"].lower():
            continue

        # Filter by availability
        if availability and availability.lower() != car["availability"].lower():
            continue

        filtered_cars.append(car)

    if len(filtered_cars) == 0:

        return {
            "message": "No cars match the selected filters."
        }

    return filtered_cars


# ---------------------------------------------------------
# 6. GET CAR BY ID - PATH PARAMETER
# ---------------------------------------------------------

@app.get("/cars/{car_id}")
def get_car_by_id(car_id: int = Path(..., gt=0)):

    for car in cars:

        if car["car_id"] == car_id:

            return car

    return JSONResponse(

        status_code=404,

        content={
            "message": f"Car with ID {car_id} not found."
        }

    )


# ---------------------------------------------------------
# 7. ADD NEW CAR - POST METHOD
# ---------------------------------------------------------

@app.post("/cars")
def add_car(car: dict = Body(...)):

    required_fields = [
        "car_id",
        "brand",
        "model",
        "year",
        "fuel_type",
        "transmission",
        "rental_price",
        "availability",
        "color",
        "seating_capacity"
    ]

    # Check whether all fields are provided
    for field in required_fields:

        if field not in car:

            return JSONResponse(

                status_code=400,

                content={
                    "message": f"Missing required field: {field}"
                }

            )

    # Check duplicate car ID
    for existing_car in cars:

        if existing_car["car_id"] == car["car_id"]:

            return JSONResponse(

                status_code=400,

                content={
                    "message": "A car with this ID already exists."
                }

            )

    # Add the new car
    cars.append(car)

    return {

        "message": "Car added successfully.",

        "car": car

    }


# ---------------------------------------------------------
# 8. UPDATE CAR - PUT METHOD
# ---------------------------------------------------------

@app.put("/cars/{car_id}")
def update_car(

    car_id: int,

    updated_data: dict = Body(...)

):

    for car in cars:

        if car["car_id"] == car_id:

            # Update existing car details
            car.update(updated_data)

            # Keep the original Car ID unchanged
            car["car_id"] = car_id

            return {

                "message": "Car updated successfully.",

                "car": car

            }

    return JSONResponse(

        status_code=404,

        content={
            "message": f"Car with ID {car_id} not found."
        }

    )


# ---------------------------------------------------------
# 9. DELETE CAR - DELETE METHOD
# ---------------------------------------------------------

@app.delete("/cars/{car_id}")
def delete_car(car_id: int):

    for index in range(len(cars)):

        if cars[index]["car_id"] == car_id:

            # Remove the car from the list
            deleted_car = cars.pop(index)

            return {

                "message": "Car deleted successfully.",

                "car": deleted_car

            }

    return JSONResponse(

        status_code=404,

        content={
            "message": f"Car with ID {car_id} not found."
        }

    )


# ---------------------------------------------------------
# END OF BACKEND CODE
# ---------------------------------------------------------
