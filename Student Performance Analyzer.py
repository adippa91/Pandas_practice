import pandas as pd
import numpy as np
rng = np.random.default_rng(seed = 1)
data = {
    "Names" : ["Adif", "Sahul", "Jawad", "Yamin", "Nabila", "Syedul", "Talha", "Krypton", "Labiba", "Fatima"],
    "Math" : rng.integers(low= 35, high = 85, size = 10),
    "Science" : rng.integers(low= 35, high = 85, size = 10),
    "English" : rng.integers(low= 35, high = 85, size = 10)
}
df = pd.DataFrame(data)
df["Average"] = ((df["Math"] + df["Science"] + df["English"]) / 3).round(2)
df["Total"] = df["Math"] + df["Science"] + df["English"]
print(f"{df[
          (df["Math"] < 40) | (df["Science"] < 40) | (df["English"] < 40) 
      ]}\n These students have failed")
df["Status"] = "Passed"
df.loc[(df["Math"] < 40) | (df["Science"] < 40) | (df["English"] < 40), "Status"] = "Failed"
print(df)
df.sort_values("Average", ascending = False)
print(df.nlargest(3, "Average"))
#df.to_csv("Student Performance Analyzer.csv", index = False)