import numpy as np
import pandas as pd

df = pd.read_csv("./data/processed/merged.csv",
                       parse_dates=["Date"],
                       date_format="%Y-%m-%d",
                       index_col=["Name", "Date"])

name = df.index.get_level_values("Name")
date = df.index.get_level_values("Date")
bad = (name == "GSPARK") & (date >= "2021-06-01") & (date <= "2021-06-30")

df = df[~bad].copy()
print("Rows removed:", bad.sum())

last = df["Last price"]
df_price_lbux_log = np.log(last / last.groupby(level="Name").shift(1)) * 100

df_price_lbux_log.loc[("GSPARK", "2021-07-01")] = np.nan

df.to_csv("./data/processed/merged_cleaned.csv")




