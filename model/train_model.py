import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = pd.read_csv("dataset1.csv")

X = data[['experience', 'education_level', 'skills']]
y = data['salary']

model = LinearRegression()

model.fit(X, y)

with open("salary_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model trained and saved!")