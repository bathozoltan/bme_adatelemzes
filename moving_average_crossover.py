import numpy as np
import pandas as pd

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

# df["in_portfolio"] = False
# for ticker, intervals in evaluation.items():
#      for buy, sell in intervals:
#           dates_after_buy = dates[(names == ticker) & (dates > buy)]
#           dates_after_sell = dates[(names == ticker) & (dates > sell)]
#           for date_after_buy in dates_after_buy:
#                  if pd.notna(df.loc[(ticker, date_after_buy), "Last price"]):
#                         real_buy_date = date_after_buy
#                         continue
#           for date_after_sell in dates_after_sell:
#                if pd.notna(df.loc[(ticker, date_after_buy), "Last price"]):
#                         real_sell_date = date_after_sell
#                         df.loc[(ticker, slice(real_buy_date,real_sell_date)), "in_portfolio"] = True
#                         break
     
# TRANSACTION COSTS



# create a column with  intervals in portfolio, reviewed every monnth 
# MA(50)>MA(200) and INBUX == True -- ASSIGN BUY
# MA(200)>(MA50) or inbux == False then --ASSIGN SELL