import pandas as pd
import numpy as np
rng = np.random.default_rng(42)
def assign_role(player):
    roles = {
        **{p: "Batsmen" for p in ["Tamim", "Mushfiq", "Shanto", "Liton", "Bojlu"]},
        **{p: "All rounder" for p in ["Shakib"]},
        **{p: "Bowlers" for p in ["Mashrafee", "Mustafiz", "Kamrul", "Mofiz", "Quddus"]}
    }
    return roles[player]
scoreboard = {
    "Players" : ["Tamim", "Shakib", "Mushfiq", "Mashrafee", "Mustafiz", "Shanto", "Liton", "Kamrul", "Bojlu", "Mofiz", "Quddus"],
    "Runs" : rng.integers(low = 1 , high = 100, size = 11),
    "Balls Faced" : rng.integers(low = 1 , high = 60, size = 11),
    "Wickets" : rng.integers(low = 1 , high = 11, size = 11),
    "Runs Conceded" : rng.integers(low = 1 , high = 50, size = 11),
    "Overs" : rng.integers(low = 1 , high = 10, size = 11)
    }
df = pd.DataFrame(scoreboard)
df["Strike Rate"] = ((df["Runs"] / df["Balls Faced"]) * 100).round(2)
df["Roles"] = df["Players"].apply(assign_role)
rol_col = df.pop("Roles")
df.insert(1,"Roles", rol_col)
df.loc[df["Roles"] == "Batsmen", ["Wickets", "Overs" , "Runs Conceded"]] = 0
df.loc[df["Roles"] == "Bowlers", ["Runs", "Balls Faced", "Strike Rate"]] = 0
df["Economy Rate"] = np.where(
    df["Overs"] == 0,0,
    ((df["Runs Conceded"]) / (df["Overs"])).round(2)
)
print(df.to_string())
top_scorer = df.nlargest(1, "Runs").iloc[0]
best_bowler = df[df["Roles"] == "Bowlers"].nsmallest(1, "Economy Rate").iloc[0]
print(f"Top Scorer is your boy {top_scorer["Players"]} with {top_scorer['Runs']} runs scored.")
print(f"Best bowler is your boy {best_bowler["Players"]} with an ecconomy rate of {best_bowler['Economy Rate']}")
df.to_csv("Cricket Scoreboard.csv", index = False)