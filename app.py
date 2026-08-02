# ============================================================
# AI Construction Cost Prediction System
# Streamlit Application
# ============================================================


import streamlit as st
import pandas as pd
import joblib






# ============================================================
# Page Configuration
# ============================================================


st.set_page_config(

    page_title="AI Construction Cost Predictor",

    page_icon="🏗️",

    layout="wide"

)



# ============================================================
# CSS Design
# ============================================================


st.markdown(

"""
<style>

.main{

background-color:#f5f7fb;

}


.title{

text-align:center;

font-size:42px;

font-weight:bold;

color:#8B4513;

}


.card{

background:white;

padding:25px;

border-radius:15px;

box-shadow:0px 0px 10px #cccccc;

}


</style>

""",

unsafe_allow_html=True

)



# ============================================================
# Load Model
# ============================================================


MODEL_FILE = "construction_cost_model.pkl"



@st.cache_resource
def load_model():

    return joblib.load(

        MODEL_FILE

    )



try:

    model = load_model()


except Exception as e:

    st.error(

        f"Model Loading Error: {e}"

    )

    st.stop()



# ============================================================
# Header
# ============================================================


st.markdown(

"<h1 class='title'>🏗️ AI Construction Cost Predictor</h1>",

unsafe_allow_html=True

)


st.write(

"Machine Learning based construction cost estimation system for civil engineering projects."

)



# ============================================================
# Input Section
# ============================================================


st.subheader(

"🏠 Project Details"

)



col1,col2,col3 = st.columns(3)



with col1:


    building_type = st.selectbox(

        "Building Type",

        [

        "Residential",

        "Apartment",

        "Villa",

        "Commercial",

        "Office",

        "Shopping Mall"

        ]

    )


    location = st.selectbox(

        "Location",

        [

        "Hyderabad",

        "Bangalore",

        "Mumbai",

        "Delhi",

        "Chennai",

        "Pune",

        "Kolkata",

        "Ahmedabad"

        ]

    )


    area = st.number_input(

        "Built-up Area (sqft)",

        500,

        20000,

        2500

    )



with col2:


    floors = st.number_input(

        "Number of Floors",

        1,

        50,

        2

    )


    bedrooms = st.number_input(

        "Bedrooms",

        1,

        10,

        3

    )


    bathrooms = st.number_input(

        "Bathrooms",

        1,

        10,

        2

    )



with col3:


    quality = st.selectbox(

        "Construction Quality",

        [

        "Low",

        "Medium",

        "High",

        "Premium"

        ]

    )


    material_quality = st.selectbox(

        "Material Quality",

        [

        "Standard",

        "Good",

        "Premium"

        ]

    )


    flooring = st.selectbox(

        "Flooring Type",

        [

        "Tiles",

        "Marble",

        "Granite",

        "Wood"

        ]

    )



col4,col5,col6 = st.columns(3)



with col4:


    roof = st.selectbox(

        "Roof Type",

        [

        "RCC",

        "Steel",

        "Concrete"

        ]

    )


    building_material = st.selectbox(

        "Building Material",

        [

        "Brick",

        "Concrete Block",

        "Fly Ash Brick"

        ]

    )



with col5:


    parking = st.number_input(

        "Parking Spaces",

        0,

        10,

        2

    )


    lift = st.selectbox(

        "Lift Available",

        [

        "Yes",

        "No"

        ]

    )



with col6:


    green = st.selectbox(

        "Green Building",

        [

        "Yes",

        "No"

        ]

    )



# ============================================================
# Cost Prediction
# ============================================================


if st.button(

    "🚀 Predict Construction Cost",

    use_container_width=True

):


    input_data = {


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

    quality,


    "Material_Quality":

    material_quality,


    "Flooring_Type":

    flooring,


    "Roof_Type":

    roof,


    "Building_Material":

    building_material,


    "Parking":

    parking,


    "Lift":

    lift,


    "Green_Building":

    green,


    "Cement_Quantity":

    int(area*0.45),


    "Steel_Quantity":

    round(area*0.006,2),


    "Material_Cost":

    int(area*400),


    "Labor_Cost":

    int(area*700),


    "Construction_Days":

    int(area/20+floors*30)


    }



    df = pd.DataFrame(

        [input_data]

    )



    try:


        prediction = model.predict(

            df

        )


        cost = int(

            prediction[0]

        )


        sqft_cost = int(

            cost / area

        )



        st.success(

            f"🏗️ Estimated Construction Cost: ₹ {cost:,}"

        )


        st.info(

            f"💰 Cost Per Sqft: ₹ {sqft_cost}"

        )



        if sqft_cost > 3000:

            st.warning(

                "Premium construction category"

            )


        else:

            st.success(

                "Cost optimized construction plan"

            )



    except Exception as e:


        st.error(

            f"Prediction Error: {e}"

        )



# ============================================================
# Analytics Dashboard
# ============================================================


st.divider()



try:

    c1,c2,c3,c4 = st.columns(4)

except:


    st.warning(

        "Analytics dataset unavailable"

    )



# ============================================================
# Footer
# ============================================================


st.divider()


st.caption(

"AI Construction Cost Prediction System | Civil Engineering + Machine Learning"

)