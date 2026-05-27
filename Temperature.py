import pandas as pd
import numpy as np
rng = np.random.default_rng(seed = 1)
temp_data = {
    "Date" : pd.date_range(start="2025-01-01", periods=365, freq="D"),
    "Temperatures(C)" : rng.uniform(low = 20, high = 50, size = 365).round(2)
}
df = pd.DataFrame(temp_data)
df["Months_num"] = df["Date"].dt.month
df["Months"] = df["Date"].dt.month_name()
monthly_average = df.groupby("Months_num")["Temperatures(C)"].mean().round(2)
monthly_average.index = df["Months"].unique()
print(monthly_average)
print(f"The Hottest day\n{df.nlargest(1,"Temperatures(C)")}")
print(f"The Coldest day\n{df.nsmallest(1,"Temperatures(C)")}")
print(df[df["Temperatures(C)"] > 35])
#Finding longest streak of days when temperature was more than 30 degrees
df["Above30"] = df["Temperatures(C)"] > 30
df["Streak_id"] = (~df["Above30"]).cumsum()
streak = df[df["Above30"]].groupby("Streak_id")["Above30"].count()
print(df.to_string())
print(f"The longest streak of days when temperature was more than 30 degrees is {streak.max()} days")
df.to_csv("Temp.csv", index = False)