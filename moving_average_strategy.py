import numpy as np
import pandas as pd
import statsmodels as sm

df = pd.read_csv("./data/processed/merged_cleaned.csv",
                 parse_dates=["Date"],
                 date_format = "%Y-%m-%d",
                 index_col=["Name", "Date"])

# create column containing 50 day and 200 day moving averages
last = df["Last price"].dropna()
df["ma50"] = last.groupby(level="Name").transform(lambda s: s.rolling(50).mean())
df["ma200"] = last.groupby(level="Name").transform(lambda s: s.rolling(200).mean())     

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
# assigning boolean array to df based on whether the stock was in bux 
df["in_bux"] = False 
for ticker, intervals in intervals_membership.items():
    for start, end in intervals:
        df.loc[(ticker, slice(start,end)), "in_bux"] = True

#review dates
dates = df.index.get_level_values("Date").unique().sort_values()
review_dates = dates.to_series().groupby(dates.to_period("M")).min()
review_dates = pd.DatetimeIndex(review_dates)

# creating row for the day of revisions in case there is no values
tickers = df.index.get_level_values("Name").unique()
for ticker in tickers:
    for date in review_dates:
        if (ticker, date) not in df.index:
                df.loc[(ticker, date), :] = np.nan
df = df.sort_index()

#forward filling ma values, in the case where there is a valid value in the near past
cols = ["ma50", "ma200"]
df[cols] = df.groupby(level="Name")[cols].ffill(limit=4)

#loop for buy or sell decisions on revision dates
evaluation = {}
for ticker in tickers:
    evaluation[ticker] = []

for ticker in tickers:
    sell_date = None
    for date in review_dates:
         if sell_date is not None and date <= sell_date:
              continue
         if (df.loc[(ticker, date), "ma50"] > df.loc[(ticker, date),"ma200"] and
             df.loc[(ticker, date), "in_bux"] == True):
              buy_date = date
              remaining_dates = review_dates[review_dates > date]
              for date_2 in remaining_dates:
                   if (df.loc[(ticker, date_2), "ma50"] < df.loc[(ticker, date_2), "ma200"] or
                       df.loc[(ticker, date), "in_bux"] == False or
                       date_2 == review_dates[-1]):
                        sell_date = date_2
                        evaluation[ticker].append((buy_date, sell_date))
                        break

#WE TRADE AFTER THE FIRST DAY WHERE THERE IS A CLOSING PRICE AFTER A REVIEW DATE
# MANAGING THAT WE ONLY TRADE WHEN THE STOCK TRADES
# BUY OR SELL ON AVERAGE PRICES OF THE NEXT DAY

names = df.index.get_level_values("Name")
dates = df.index.get_level_values("Date")

df["in_portfolio"] = False
for ticker, intervals in evaluation.items():
     for buy, sell in intervals:
          dates_after_buy = dates[(names == ticker) & (dates > buy)]
          dates_after_sell = dates[(names == ticker) & (dates > sell)]
          for date_after_buy in dates_after_buy:
                 if pd.notna(df.loc[(ticker, date_after_buy), "Last price"]):
                        real_buy_date = date_after_buy
                        continue
          for date_after_sell in dates_after_sell:
               if pd.notna(df.loc[(ticker, date_after_buy), "Last price"]):
                        real_sell_date = date_after_sell
                        df.loc[(ticker, slice(real_buy_date,real_sell_date)), "in_portfolio"] = True
                        break
     
# TRANSACTION COSTS



# create a column with  intervals in portfolio, reviewed every monnth 
# MA(50)>MA(200) and INBUX == True -- ASSIGN BUY
# MA(200)>(MA50) or inbux == False then --ASSIGN SELL