# ============================================================
# AI Construction Cost Prediction System
# Prediction Engine
# ============================================================


import joblib
import pandas as pd



# ============================================================
# Configuration
# ============================================================


MODEL_FILE = "construction_cost_model.pkl"



# ============================================================
# Load Model
# ============================================================


def load_prediction_model():

    model = joblib.load(

        MODEL_FILE

    )

    return model



# ============================================================
# Calculate Prediction
# ============================================================


def predict_construction_cost(input_data):


    model = load_prediction_model()



    # Convert input dictionary to dataframe

    df = pd.DataFrame(

        [input_data]

    )



    prediction = model.predict(

        df

    )


    cost = float(

        prediction[0]

    )


    return round(

        cost,

        2

    )



# ============================================================
# Cost Per Sqft Calculation
# ============================================================


def calculate_cost_per_sqft(

        total_cost,

        area

):


    if area <= 0:

        return 0



    return round(

        total_cost / area,

        2

    )



# ============================================================
# Construction Recommendation
# ============================================================


def generate_recommendation(

        cost_per_sqft,

        quality

):


    recommendation = ""



    if cost_per_sqft < 1800:


        recommendation = (

            "Economical construction plan. "
            "Consider improving material quality."

        )



    elif cost_per_sqft < 3000:


        recommendation = (

            "Standard quality construction "
            "with balanced cost."

        )



    else:


        recommendation = (

            "Premium construction category "
            "with high quality materials."

        )



    if quality == "Premium":


        recommendation += (

            " Premium materials selected."

        )



    return recommendation



# ============================================================
# Complete Analysis
# ============================================================


def analyze_project(input_data):


    total_cost = predict_construction_cost(

        input_data

    )


    area = input_data[

        "Area_sqft"

    ]



    cost_per_sqft = calculate_cost_per_sqft(

        total_cost,

        area

    )



    suggestion = generate_recommendation(

        cost_per_sqft,

        input_data[

            "Construction_Quality"

        ]

    )



    return {


        "Estimated Construction Cost":

            total_cost,


        "Cost Per Sqft":

            cost_per_sqft,


        "Recommendation":

            suggestion


    }



# ============================================================
# Testing
# ============================================================


if __name__ == "__main__":



    project = {


        "Building_Type":

        "Villa",



        "Location":

        "Hyderabad",



        "Area_sqft":

        2500,



        "Floors":

        2,



        "Bedrooms":

        4,



        "Bathrooms":

        3,



        "Construction_Quality":

        "Premium",



        "Material_Quality":

        "Premium",



        "Flooring_Type":

        "Marble",



        "Roof_Type":

        "RCC",



        "Building_Material":

        "Concrete Block",



        "Parking":

        2,



        "Lift":

        "No",



        "Green_Building":

        "Yes",



        "Cement_Quantity":

        1200,



        "Steel_Quantity":

        18,



        "Material_Cost":

        900000,



        "Labor_Cost":

        2000000,



        "Construction_Days":

        240

    }



    result = analyze_project(

        project

    )



    print(result)