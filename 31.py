import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load car_crashes dataset
car = sns.load_dataset("car_crashes")
print(car.head())


# Q1. Create NumPy array of total crashes
total_crashes = car["total"].to_numpy()

print("\nTotal Crashes:")
print(total_crashes)


# Q2. Create Pandas Series for alcohol-related crashes
alcohol = pd.Series(car["alcohol"])

print("\nAlcohol Series:")
print(alcohol)


# Q3. Check and fill missing values using mean
missing_value = car["not_distracted"].isnull().sum()

print("\nMissing Values:", missing_value)

car["not_distracted"] = car["not_distracted"].fillna(
    car["not_distracted"].mean()
)

print("Missing Values After Filling:",
      car["not_distracted"].isnull().sum())


# Q4. Select rows where speeding > median
median_speeding = car["speeding"].median()

result = car[car["speeding"] > median_speeding]

print("\nMedian Speeding:", median_speeding)
print("\nRows where speeding is greater than median:")
print(result)


# Q5. Scatter Plot: Alcohol vs Speeding
plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=car,
    x="alcohol",
    y="speeding",
    color="purple",
    marker="o"
)

plt.title("Alcohol vs Speeding")
plt.xlabel("Alcohol")
plt.ylabel("Speeding