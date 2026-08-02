# ============================================================
# AI Construction Cost Prediction System
# Model Training Module
# ============================================================


import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

from sklearn.compose import ColumnTransformer

from sklearn.pipeline import Pipeline

from sklearn.preprocessing import OneHotEncoder

from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)

from sklearn.metrics import (
    mean_absolute_error,
    r2_score
)

from xgboost import XGBRegressor



# ============================================================
# Configuration
# ============================================================


DATASET_FILE = "construction_cost_dataset.csv"

MODEL_FILE = "construction_cost_model.pkl"



# ============================================================
# Load Dataset
# ============================================================


print("Loading Dataset...")


df = pd.read_csv(

    DATASET_FILE

)



print(

    "Dataset Shape:",

    df.shape

)



# ============================================================
# Separate Features and Target
# ============================================================


X = df.drop(

    "Construction_Cost",

    axis=1

)


y = df[

    "Construction_Cost"

]



# ============================================================
# Feature Types
# ============================================================


categorical_features = [

    "Building_Type",

    "Location",

    "Construction_Quality",

    "Material_Quality",

    "Flooring_Type",

    "Roof_Type",

    "Building_Material",

    "Lift",

    "Green_Building"

]



numeric_features = [

    "Area_sqft",

    "Floors",

    "Bedrooms",

    "Bathrooms",

    "Parking",

    "Cement_Quantity",

    "Steel_Quantity",

    "Material_Cost",

    "Labor_Cost",

    "Construction_Days"

]



# ============================================================
# Preprocessing
# ============================================================


preprocessor = ColumnTransformer(

    transformers=[


        (

        "categorical",

        OneHotEncoder(

            handle_unknown="ignore"

        ),

        categorical_features

        ),



        (

        "numeric",

        "passthrough",

        numeric_features

        )

    ]

)



# ============================================================
# Train Test Split
# ============================================================


X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42

)



# ============================================================
# Models
# ============================================================


models = {


    "Random Forest":

    RandomForestRegressor(

        n_estimators=150,

        random_state=42,

        n_jobs=-1

    ),



    "Gradient Boosting":

    GradientBoostingRegressor(

        n_estimators=100,

        random_state=42

    ),



    "XGBoost":

    XGBRegressor(

        n_estimators=200,

        learning_rate=0.05,

        max_depth=6,

        random_state=42,

        n_jobs=-1

    )


}



best_model = None

best_score = 0



# ============================================================
# Training
# ============================================================


for name, model in models.items():


    print()

    print(

        "Training:",

        name

    )



    pipeline = Pipeline(


        steps=[


            (

            "preprocessor",

            preprocessor

            ),



            (

            "model",

            model

            )

        ]

    )



    pipeline.fit(

        X_train,

        y_train

    )



    predictions = pipeline.predict(

        X_test

    )



    score = r2_score(

        y_test,

        predictions

    )


    error = mean_absolute_error(

        y_test,

        predictions

    )


    print(

        "R2 Score:",

        round(score,4)

    )


    print(

        "MAE:",

        round(error,2)

    )



    if score > best_score:


        best_score = score


        best_model = pipeline



# ============================================================
# Save Best Model
# ============================================================


joblib.dump(

    best_model,

    MODEL_FILE

)



print()

print(

    "Training Completed Successfully!"

)


print(

    "Best R2 Score:",

    round(best_score,4)

)


print(

    "Model Saved:",

    MODEL_FILE

)