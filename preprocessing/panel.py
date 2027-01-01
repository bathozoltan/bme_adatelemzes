import numpy as np
import pandas as pd
from itertools import pairwise

df = pd.read_csv("./data/processed/merged_cleaned.csv",
                 parse_dates=["Date"],
                 date_format = "%Y-%m-%d",
                 index_col=["Name", "Date"])

# review dates such that the review date is the first day one of the stocks trade in a month/year
dates = df.index.get_level_values("Date").unique().sort_values()

review_dates_monthly = dates.to_series().groupby(dates.to_period("M")).min()
review_dates_yearly = dates.to_series().groupby(dates.to_period("Y")).min()
review_dates_yearly = review_dates_yearly.iloc[1:]

# na row in case of missing index value
tickers = df.index.get_level_values("Name").unique()

for ticker in tickers:
    for date in review_dates_yearly:
        if (ticker, date) not in df.index:
                df.loc[(ticker, date), :] = np.nan
    for date in review_dates_monthly:
         if (ticker, date) not in df.index:
              df.loc[(ticker, date), :] = np.nan
df = df.sort_index()

# columns containing 50 day and 200 day moving averages
last = df["Last price"].dropna()
df["ma50"] = last.groupby(level="Name").transform(lambda s: s.rolling(50).mean())
df["ma200"] = last.groupby(level="Name").transform(lambda s: s.rolling(200).mean()) 

#forward filling ma values, in the case where there is a valid value in the near past
cols = ["ma50", "ma200"]
df[cols] = df.groupby(level="Name")[cols].ffill(limit=4)

# column containing the one year return of the stock so far
temporary_df = df.copy()
temporary_df["Last price"] = temporary_df["Last price"].ffill(limit = 4)

for ticker in tickers:
    for previous, date in pairwise(review_dates_yearly):
        df.loc[(ticker, date), "year_return"] = ((temporary_df.loc[(ticker, date), "Last price"]) / 
                                                 (temporary_df.loc[(ticker, previous), "Last price"]))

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
    "ZWACK":       [(START, "2018-09-23"), ("2023-03-20", "2023-09-17"), ("2025-10-01", "2026-09-30")],
}
# assigning boolean array to df based on whether the stock was in bux 
df["in_bux"] = False 
for ticker, intervals in intervals_membership.items():
    for start, end in intervals:
        df.loc[(ticker, slice(start,end)), "in_bux"] = True

# no missing values when in bux
# sanity_check = df[(df.index.get_level_values("Name").isin(tickers)) &
#                (df.index.get_level_values("Date").isin(review_dates_yearly)) &
#                (df["in_bux"]) ]

# interest rates for the dates
interest_rates = pd.read_csv ("./data/processed/interest_rates.csv", 
                              index_col="Date", date_format="%Y-%m-%d")
interest_rates = interest_rates.sort_index()

interest_rates_dates = interest_rates.index.get_level_values("Date")
for ticker in tickers:
    for previous, date in pairwise(interest_rates_dates):
            df.loc[(ticker, slice(previous,date)), "interest_rate"] = interest_rates.loc[previous, "interest_rate"]
            if date == interest_rates_dates.max():
                df.loc[(ticker, slice(date, None)), "interest_rate"] = interest_rates.loc[date, "interest_rate"] 
