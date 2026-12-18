import numpy as np
import pandas as pd
import statsmodels as sm

df = pd.read_csv("./data/processed/merged_cleaned.csv",
                 parse_dates=["Date"],
                 date_format = "%Y-%m-%d",
                 index_col=["Name", "Date"])

# create column containing 50 day and 200 day moving averages
last = df["Last price"].dropna()
df["ma50 price"] = last.groupby(level="Name").transform(lambda s: s.rolling(50).mean())
df["ma200 price"] = last.groupby(level="Name").transform(lambda s: s.rolling(200).mean())
# the interval of being a member in the BUX index for the constituents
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
    "ZWACK":       [(START, "2018-09-23"), ("2023-03-20", "2023-09-17"), ("2025-10-01", "2026-09-30")],
}

# assigning boolean array based on whether the stock was in bux 
df["in_bux"] = False 
for ticker, intervals in intervals_membership.items():
    for start, end in intervals:
        df.loc[(ticker, slice(start,end)), "in_bux"] = True

#review dates
dates = df.index.get_level_values("Date").unique().sort_values()
review_dates = dates.to_series().groupby(dates.to_period("M")).min()
review_dates = pd.DatetimeIndex(review_dates)

tickers = df.index.get_level_values("Name").unique()

# df for buy or sell decisions
cols = ["ma50 price", "ma200 price"]
df = df.sort_index()
df[cols] = df.groupby(level="Name")[cols].ffill(limit=4)

df_revision = df.loc[(slice(None), review_dates), :].copy()

# MANAGING THAT WE ONLY TRADE WHEN THE STOCK TRADES
# BUY OR SELL ON AVERAGE PRICES OF THE NEXT DAY
# TRANSACTION COSTS


portfolio = {}
for ticker in tickers:
    portfolio[ticker] = []

for ticker in tickers:
    ticker_dates = review_dates
    for date in ticker_dates:
        if df.loc[(ticker, date), "ma50 price"] > df.loc[(ticker, date), "ma200 price"] :
            buy_date = date
            remaining_dates = ticker_dates[ticker_dates > buy_date]
            for remaining_date in remaining_dates:
                if df.loc[(ticker, remaining_date), "ma200 price"] > df.loc[(ticker, remaining_date), "ma50 price"] :
                    sell_date = remaining_date
                    portfolio[ticker].append((buy_date, sell_date))
                    ticker_dates = ticker_dates[ticker_dates > sell_date]

# print (portfolio)


# create a column with  intervals in portfolio, reviewed every monnth 
# MA(50)>MA(200) and INBUX == True -- ASSIGN BUY
# MA(200)>(MA50) or inbux == False then --ASSIGN SELL




