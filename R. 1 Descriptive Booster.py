

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# STEP 1: Create Dataset
# -------------------------------

data = {
    "Household_ID":[1,2,3,4,5,6,7,8,9,10,
                    11,12,13,14,15,16,17,18,19,20,
                    21,22,23,24,25,26,27,28,29,30],

    "Age_of_Household_Head":[45,38,50,29,41,35,55,32,47,39,
                             28,44,36,52,31,46,40,27,53,34,
                             48,37,30,56,42,33,49,26,51,43],

    "Household_Income":[35000,52000,78000,25000,61000,48000,92000,30000,67000,54000,
                        22000,73000,51000,85000,34000,69000,56000,21000,88000,47000,
                        71000,50000,28000,95000,62000,39000,76000,20000,83000,64000],

    "Education_Level":["Primary","Secondary","Graduate","Primary","Graduate","Secondary",
                       "Post-Graduate","Primary","Graduate","Secondary",
                       "Primary","Graduate","Secondary","Post-Graduate","Primary",
                       "Graduate","Secondary","Primary","Post-Graduate","Secondary",
                       "Graduate","Secondary","Primary","Post-Graduate","Graduate",
                       "Secondary","Graduate","Primary","Post-Graduate","Graduate"],

    "Family_Size":[5,4,3,6,4,5,3,4,5,4,
                   6,3,5,2,4,5,4,6,3,5,
                   4,4,5,2,4,5,3,6,3,4],

    "Owns_House":["Yes","No","Yes","No","Yes","No","Yes","No","Yes","Yes",
                  "No","Yes","No","Yes","No","Yes","Yes","No","Yes","No",
                  "Yes","No","No","Yes","Yes","No","Yes","No","Yes","Yes"],

    "Urban_Rural":["Rural","Urban","Urban","Rural","Urban","Rural","Urban","Rural","Urban","Urban",
                   "Rural","Urban","Rural","Urban","Rural","Urban","Urban","Rural","Urban","Rural",
                   "Urban","Urban","Rural","Urban","Urban","Rural","Urban","Rural","Urban","Urban"]
}

df = pd.DataFrame(data)

# Save CSV
df.to_csv("household_data.csv", index=False)

# -------------------------------
# STEP 2: Show Data
# -------------------------------
print("First 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Shape:")
print(df.shape)

# -------------------------------
# STEP 3: Statistics
# -------------------------------
print("\nMean Income:", df["Household_Income"].mean())
print("Median Income:", df["Household_Income"].median())
print("Mode Income:", df["Household_Income"].mode()[0])

print("Range:", df["Household_Income"].max() - df["Household_Income"].min())
print("Variance:", df["Household_Income"].var())
print("Standard Deviation:", df["Household_Income"].std())

# -------------------------------
# STEP 4: Histogram
# -------------------------------
plt.hist(df["Household_Income"], bins=10, rwidth=0.5)
plt.title("Income Distribution")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.show()

# -------------------------------
# STEP 5: Boxplot
# -------------------------------
plt.boxplot(df["Household_Income"])
plt.title("Income Boxplot")
plt.show()

# -------------------------------
# STEP 6: Bar Chart
# -------------------------------
df["Education_Level"].value_counts().plot(kind='bar')
plt.title("Education Level Count")
plt.xlabel("Education Level")
plt.ylabel("Count")
plt.show()

# -------------------------------
# STEP 7: Pie Chart
# -------------------------------
df["Urban_Rural"].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title("Urban vs Rural")
plt.ylabel("")
plt.show()

# -------------------------------
# STEP 8: Sampling
# -------------------------------
sample = df.sample(10)

print("\nRandom Sample:")
print(sample)

print("\nSample Mean Income:", sample["Household_Income"].mean())

# -------------------------------
# STEP 9: Add Outlier
# -------------------------------
df.loc[30] = [31,45,200000,"Graduate",4,"Yes","Urban"]

print("\nMean After Outlier:", df["Household_Income"].mean())
print("Median After Outlier:", df["Household_Income"].median())

# -------------------------------
# STEP 10: Histogram with Outlier
# -------------------------------
plt.hist(df["Household_Income"], bins=10 , rwidth=0.5)
plt.title("Income Distribution with Outlier")
plt.xlabel("Income")
plt.ylabel("Frequency")
plt.show()