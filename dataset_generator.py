# ============================================================
# AI Construction Cost Prediction System
# Dataset Generator
# Generates 100,000 realistic construction records
# ============================================================


import pandas as pd
import random
import numpy as np



# ============================================================
# Configuration
# ============================================================


NUM_RECORDS = 100000

OUTPUT_FILE = "construction_cost_dataset.csv"



# ============================================================
# Categories
# ============================================================


BUILDING_TYPES = [

    "Residential",
    "Apartment",
    "Villa",
    "Commercial",
    "Office",
    "Shopping Mall"

]


LOCATIONS = [

    "Hyderabad",
    "Bangalore",
    "Mumbai",
    "Delhi",
    "Chennai",
    "Pune",
    "Kolkata",
    "Ahmedabad"

]


CONSTRUCTION_QUALITY = [

    "Low",
    "Medium",
    "High",
    "Premium"

]


MATERIAL_QUALITY = [

    "Standard",
    "Good",
    "Premium"

]


FLOORING_TYPES = [

    "Tiles",
    "Marble",
    "Granite",
    "Wood"

]


ROOF_TYPES = [

    "RCC",
    "Steel",
    "Concrete"

]


BUILDING_MATERIALS = [

    "Brick",
    "Concrete Block",
    "Fly Ash Brick"

]


YES_NO = [

    "Yes",
    "No"

]



# ============================================================
# Helper Functions
# ============================================================


def choice(data):

    return random.choice(data)



def construction_rate(location):


    rates = {


        "Mumbai":3200,

        "Delhi":2800,

        "Bangalore":2600,

        "Hyderabad":2400,

        "Chennai":2300,

        "Pune":2400,

        "Kolkata":2100,

        "Ahmedabad":2000

    }


    return rates[location]



# ============================================================
# Generate Dataset
# ============================================================


records = []



for i in range(NUM_RECORDS):


    location = choice(
        LOCATIONS
    )


    building_type = choice(
        BUILDING_TYPES
    )


    area = random.randint(

        500,

        8000

    )


    floors = random.randint(

        1,

        20

    )


    bedrooms = random.randint(

        1,

        6

    )


    bathrooms = random.randint(

        1,

        5

    )



    construction_quality = choice(

        CONSTRUCTION_QUALITY

    )


    material_quality = choice(

        MATERIAL_QUALITY

    )


    flooring = choice(

        FLOORING_TYPES

    )


    roof = choice(

        ROOF_TYPES

    )


    material = choice(

        BUILDING_MATERIALS

    )


    parking = random.randint(

        0,

        5

    )


    green_building = choice(

        YES_NO

    )


    lift = choice(

        YES_NO

    )



    # Material Estimation


    cement_quantity = int(

        area * random.uniform(

            0.35,

            0.55

        )

    )


    steel_quantity = round(

        area * random.uniform(

            0.004,

            0.008

        ),

        2

    )



    # Cost Calculation


    base_rate = construction_rate(

        location

    )



    quality_factor = {


        "Low":0.85,

        "Medium":1.0,

        "High":1.25,

        "Premium":1.5

    }



    material_factor = {


        "Standard":1.0,

        "Good":1.15,

        "Premium":1.35

    }



    material_cost = (

        cement_quantity * 450

        +

        steel_quantity * 75000

    )



    labor_cost = (

        area *

        random.randint(

            400,

            900

        )

    )



    construction_cost = (

        area

        *

        base_rate

        *

        quality_factor[construction_quality]

        *

        material_factor[material_quality]

    )



    construction_cost += (

        material_cost

        +

        labor_cost

    )



    if lift=="Yes":

        construction_cost += 800000



    if green_building=="Yes":

        construction_cost += 500000



    construction_days = int(

        area / 20

        +

        floors * 30

        +

        random.randint(

            30,

            120

        )

    )



    records.append(


        {


        "Building_Type":

        building_type,


        "Location":

        location,


        "Area_sqft":

        area,


        "Floors":

        floors,


        "Bedrooms":

        bedrooms,


        "Bathrooms":

        bathrooms,


        "Construction_Quality":

        construction_quality,


        "Material_Quality":

        material_quality,


        "Flooring_Type":

        flooring,


        "Roof_Type":

        roof,


        "Building_Material":

        material,


        "Parking":

        parking,


        "Lift":

        lift,


        "Green_Building":

        green_building,


        "Cement_Quantity":

        cement_quantity,


        "Steel_Quantity":

        steel_quantity,


        "Material_Cost":

        round(material_cost,2),


        "Labor_Cost":

        round(labor_cost,2),


        "Construction_Days":

        construction_days,


        "Construction_Cost":

        round(

            construction_cost,

            2

        )


        }

    )



# ============================================================
# Save CSV
# ============================================================


df = pd.DataFrame(

    records

)



df.to_csv(

    OUTPUT_FILE,

    index=False

)



print(

    "Dataset Generated Successfully!"

)


print(

    f"Total Records: {len(df)}"

)


print(

    f"Saved File: {OUTPUT_FILE}"

)