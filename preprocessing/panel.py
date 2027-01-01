import numpy as np
import pandas as pd
from itertools import pairwise

df = pd.read_csv("./data/processed/merged_cleaned.csv",
    parse_dates=["Date"],
    date_format = "%Y-%m-%d",
    usecols=["Name", "Date","Last price", "Average price", "Volume (HUF value)", "Volume (EUR value)",
             "Number of trades", "Capitalization", "Currency"],
    index_col=["Name", "Date"])

# the intervals of membership in BUX
START, END = "2016-11-01", "2026-11-01"
intervals_membership = {
"4IG":         [("2019-03-18", END)],
"AKKO":        [(START, "2017-09-17"), ("2020-09-21", "2023-09-17")],
"ALTEO":       [("2021-03-22", END)],
"ANY":         [(START, END)],
"APPENINN":    [(START, "2022-09-18"), ("2024-03-18", END)],
"AUTOWALLIS":  [("2019-03-18", END)],
"BIF":         [("2019-03-18", "2020-09-20"), ("2023-09-18", "2024-09-22")],
"CIGPANNONIA": [(START, "2026-03-31")],
"DELTA":       [("2023-03-20", "2025-09-30")],
"ELMU":        [(START, "2018-03-18")],
"EMASZ":       [(START, "2019-03-17")],
"GRANIT":      [("2025-04-01", END)],
"GSPARK":      [(START, END)],
"KONZUM":      [("2017-09-18", "2019-06-24")],
"MASTERPLAST": [("2021-03-22", END)],
"MBHBANK":     [("2026-04-01", END)],
"MBHJB":       [(START, "2020-03-22")],
"MOL":         [(START, END)],
"MTELEKOM":    [(START, END)],
"OPUS":        [(START, END)],
"OTP":         [(START, END)],
"PANNERGY":    [(START, "2025-03-31"), ("2026-04-01", END)],
"RABA":        [(START, "2019-03-17")],
"RICHTER":     [(START, END)],
"SPLUS":       [("2026-04-01", END)],
"WABERERS":    [("2017-09-18", END)],
"ZWACK":       [(START, "2018-09-23"), ("2023-03-20", "2023-09-17"), ("2025-10-01", "2026-09-30")]}

df["in_bux"] = False 
for ticker, intervals in intervals_membership.items():
    for start, end in intervals:
        df.loc[(ticker, slice(start,end)), "in_bux"] = True

# adjusted prices
dividends = pd.read_csv("./data/processed/dividends.csv",
    parse_dates=["Date"],
    date_format = "%Y-%m-%d",
    index_col=["Name", "Date"])

df = df.join(dividends, how="left")
df["Dividends"] = df["Dividends"].fillna(0)
df ["Adjusted price"] = df["Last price"]

# the dividend amounts are assumed to be reinvested into the stock
tickers = df.index.get_level_values("Name").unique()
for ticker in tickers:
    for date in df.loc[ticker].index:
        if df.loc[(ticker, date), "Dividends"] != 0:
            dividend = df.loc[(ticker, date), "Dividends"]
            if pd.isna (df.loc[(ticker, date), "Average price"]):
                buy_price = df.loc[(ticker, slice(date, None)), "Average price"].dropna().iloc[0]
            else:
                buy_price = df.loc[(ticker, date), "Average price"]
            df.loc[(ticker, slice(date, None)), "Adjusted price"] *= 1 + dividend / buy_price

# moving average values for the moving average strategy
adjusted_prices = df["Adjusted price"].dropna()

df["ma50"] = adjusted_prices.groupby(level="Name").transform(lambda s: s.rolling(50).mean())
df["ma200"] = adjusted_prices.groupby(level="Name").transform(lambda s: s.rolling(200).mean()) 
#forward filling ma values, in the case where there is a valid value in the near past
cols = ["ma50", "ma200"]
df[cols] = df.groupby(level="Name")[cols].ffill(limit=4)
# column of moving average ratios
df["ma_ratio"] = df["ma50"] / df["ma200"]

# risk-free rates
risk_free_rate = pd.read_csv("./data/processed/yields.csv",
    parse_dates=["Date"],
    date_format = "%Y-%m-%d")
risk_free_rate = risk_free_rate[risk_free_rate["Tenor"] == "12M"]
risk_free_rate = risk_free_rate.drop(columns="Tenor")
# merging original df with yields df
df = df.reset_index()
df = df.merge(risk_free_rate, on=["Date", "Currency"], how="left")
df = df.set_index(["Name", "Date"])

# one year return (based on first trading day of the year)
dates = df.index.get_level_values("Date").unique()
review_dates_monthly = dates.to_series().groupby(dates.to_period("M")).min()
review_dates_yearly = dates.to_series().groupby(dates.to_period("Y")).min()
review_dates_yearly = review_dates_yearly.iloc[1:]

temporary_df = df.copy()
temporary_df["Adjusted price"] = temporary_df.groupby(level="Name")["Adjusted price"].ffill(limit = 4)

tickers = df.index.get_level_values("Name").unique()
for ticker in tickers:
    for previous, date in pairwise(review_dates_yearly):
        if ((ticker,date) not in df.index) or ((ticker, previous) not in df.index):
            continue
        year_return = ((temporary_df.loc[(ticker, date), "Adjusted price"]) / (temporary_df.loc[(ticker, previous), "Adjusted price"])) - 1
        risk_free_rate = temporary_df.loc[(ticker, previous), "Yield"]
        df.loc[(ticker, date), "year_return"] = year_return
        df.loc[(ticker,date), "year_return_over_risk_free"] = (year_return - risk_free_rate)

df.to_csv("./data/processed/panel.csv")

