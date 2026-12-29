import pandas as pd

interest_rates = pd.read_excel("./data/raw/interest_rate.xlsx")
interest_rates.to_csv("./data/raw/interest_rates_raw.csv")

df_raw = pd.read_csv("./data/raw/interest_rates_raw.csv",)
df_raw = df_raw.rename(columns={df_raw.columns[1]: "Date", df_raw.columns[2]: "interest_rate"})

df = df_raw[["Date", "interest_rate"]]

df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)

df = df[df.index.get_level_values("Date") > pd.Timestamp("2016-05-01")]

df.to_csv("./data/processed/interest_rates.csv")

# + EUR base rate (GSPARK, SPLUS)