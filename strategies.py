import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("./data/processed/merged_cleaned.csv",
                 parse_dates=["Date"],
                 date_format = "%Y-%m-%d",
                 index_col=["Name", "Date"])

last = df["Last price"].dropna()

df["MA50 price"] = last.groupby(level="Name").transform(lambda s: s.rolling(50).mean())
df["MA200 price"] = last.groupby(level="Name").transform(lambda s: s.rolling(200).mean())

START, END = "2016-11-01", "2026-11-01"

intervals = {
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
    "ZWACK":       [(START, "2018-09-23"), ("2023-03-20", "2023-09-17"), ("2025-10-01", "2026-09-30")],
}




# columns with boy or sell rating
# if MA(50) > MA(200) buy , sell otherwise

name = df.index.get_level_values("Name")
date = df.index.get_level_values("Date")

df["In BUX"] = False
for ticker, periods in intervals.items():
    for start, end in periods:
        df.loc[(name == ticker) & (date >= start) & (date <= end), "In BUX"] = True

# list of 
trading_days = df.index.get_level_values("Date").unique().sort_values()

for day in pd.date_range("2017-08-16", "2026-10-30", freq="30D"):
    review_day = trading_days[trading_days >= day][0]   # this day, or the next trading day
    prices = df.xs(review_day, level="Date")            # all tickers on that day
    print(review_day, len(prices))





# df["In Portfolio"] = False




# df.loc["4IG"] 





# checking every month
# in bux and MA50>MA200 : BUY
# not in bux or MA50<MA200 : SELL




# df_portfolio = df.groupby(level="Name")







#transaction_rules = 

# start from t+300
# if MA50>MA200 buy - hold untill MA50<MA200 : output. a tuple with 2 dates do for the whole stock
# 


# KONZUM - 2017-09-18-2019-06-24 - HU0000160650
# ELMŰ - 2016-11-01-2018-03-18
# OPUS - 2016-11-01-2026-11-01 - HU0000110226
# ÉMÁSZ - 2016-11-01-2019-03-17
# RÁBA - 2016-11-01-2019-03-17
# MBHJB - 2016-11-01-2020-03-22
# 4IG - 2019-03-18-2026-11-01
# AKKO - 2016-11-01-2017-09-17; 2020-09-21-2023-09-17
# AUTOWALLIS - 2019-03-18-2026-11-01
# BIF - 2019-03-18-2020-09-20; 2023-09-18-2024-09-22.
# WABERERS- 2017-09-18-2026-11-01
# ANY- 2016-11-01-2026-11-01
# APPENINN - 2016-11-01-2022-09-18; 2024-03-18-2026-11-01
# CIGPANNONIA - 2016-11-01-2026-03-31
# GSPARK - 2016-11-01-2026-11-01
# MTELEKOM - 2016-11-01-2026-11-01
# MOL - 2016-11-01-2026-11-01
# OTP - 2016-11-01-2026-11-01
# PANNERGY - 2016-11-01-2025-03-31; 2026-04-01-2026-11-01
# RICHTER - 2016-11-01-2026-11-01
# ZWACK - 2016-11-01-2018-09-23; 2023-03-20-2023-09-17; 2025-10-01-2026-09-30
# MBHBANK - 2026-04-01-2026-11-01, 
# # SPLUS - 2026-04-01-2026-11-01, 
# # GRANIT - 2025-04-01-2026-11-01
# DELTA - 2023-03-20-2025-09-30, 
# # ALTEO - 2021-03-22-2026-11-01
# MASTERPLAST - 2021-03-22-2026-11-01
