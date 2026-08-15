import pandas as pd
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_absolute_error, r2_score


# ================= LOAD DATA =================

df = pd.read_csv(
    "data/AI_Teaching_Enhancement_Dataset.csv"
)


print("Dataset Loaded")
print(df.head())



# ================= PREPROCESSING =================

df = df.dropna()


# Encode categorical columns

encoder = LabelEncoder()

for col in df.select_dtypes(include="object").columns:

    df[col] = encoder.fit_transform(df[col])



# ================= FEATURES AND TARGET =================


X = df.drop(
    "overall_teaching_score",
    axis=1
)


y = df[
    "overall_teaching_score"
]



# ================= TRAIN TEST SPLIT =================


X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,
    test_size=0.2,
    random_state=42

)



# ================= TRAIN MODEL =================


model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)


model.fit(
    X_train,
    y_train
)



# ================= EVALUATION =================


prediction = model.predict(
    X_test
)


print(
    "MAE:",
    mean_absolute_error(y_test, prediction)
)


print(
    "R2 Score:",
    r2_score(y_test, prediction)
)



# ================= SAVE MODEL =================


os.makedirs(
    "model",
    exist_ok=True
)


with open(
    "model/model.pkl",
    "wb"
) as file:

    pickle.dump(
        model,
        file
    )


print(
    "✅ model.pkl created successfully"
)