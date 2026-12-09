import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df_price = pd.read_csv("./data/merged.csv",
                 parse_dates=["Date"],
                 date_format = "%Y-%m-%d",
                 index_col=["Name", "Date"])

# I. EDA (prices adjusted, nan, consistency)

def plot_data (df, corpact_date, plot_title, export_name):
    fig, ax = plt.subplots(layout="constrained", figsize=(10,4))
    ax.plot(df.index.values, df, color = "black", label = "stock return")
    ax.plot(pd.to_datetime(corpact_date) , df.loc[corpact_date],
            "h", label = "corporate action date", 
            markersize = 12, color = "purple")
    ax.set(xlabel="Date", ylabel="Return (%)", title = plot_title)
    ax.grid()
    ax.legend()
    fig.savefig(export_name + ".svg")

# 1: Stock splits (KONZUM, 1:10 split at 2018-10-10)

# df_konzum = (df_price.loc["KONZUM"].loc["2018-10-01" : "2018-10-20"])
# df_konzum_log = np.log(df_konzum / df_konzum.shift(1))
# plot_data(df = df_konzum_log,
#           corpact_date = "2018-10-10",
#           plot_title = "Konzum Stock Split",
#           export_name = "konzum_stock_split")

# 2: Dividends (otp)

# 2026-05-21 : 1.129,08HUF
# 2025-05-23 : 995,69HUF
# 2024-05-24 : 539,45HUF


# df_otp_1 = df_price.loc["OTP"].loc["2026-04-21" : "2026-06-21"]
# df_otp_1 = ( df_otp_1["Open price"].shift(-1) / df_otp_1["Last price"] - 1 ) * 100

# plot_data (df_otp_1, "2026-05-20", "otp osztalek", "fasz")

# df_otp_2 = df_price.loc["OTP"].loc["2025-03-23" : "2025-05-27"]
# print (df_otp_2["Open price"].shift(-1) / df_otp_2["Last price"])

# df_otp_3 = df_price.loc["OTP"].loc["2024-03-24" : "2024-05-28"]
# print (df_otp_3["Open price"].shift(-1) / df_otp_3["Last price"])


# print (df_otp_1["Open price"].shift(1) - df_otp_1["Last price"])

# print (df_otp_2["Last price"] - df_otp_2["Open price"].shift(1))

# df_otp_3 = df_price.loc["OTP"].loc["2024-03-24" : "2024-05-26"]
# print (df_otp_3["Last price"] - df_otp_3["Open price"].shift(1))



# plot the expected and realized loss / number ??

# calculate the chance of getting 3 values (t-test, p)



def plot_data_div (df, corpact_date, plot_title, eprice_change):
    fig, ax = plt.subplots(layout="constrained", figsize=(10,4))
    ax.plot(df.index.values, df, color = "black", label = "stock return")
    ax.axhline(eprice_change, color="black", linestyle="--", label = "expected price decrease")
    ax.plot(pd.to_datetime(corpact_date) , df.loc[corpact_date],
            "h", label = "corporate action date", 
            markersize = 12, color = "purple")
    ax.set(xlabel="date", ylabel="overnight price change", title = plot_title)
    ax.grid()
    fig.savefig("otp_div_2026.svg")
    ax.legend()

df_otp_1 = df_price.loc["OTP"].loc["2026-03-21" : "2026-07-21"]
df_otp_1 = df_otp_1["Open price"] - df_otp_1["Last price"].shift(1) 
plot_data_div (df_otp_1, "2026-05-21", "OTP dividend 2026", -1129)




















# 2016.11.01-2026.11.01

# KONZUM - 2017-09-18-2019-06-24 - HU0000160650
# 2012.06.26 1:4 split
# 2018. 10.10. 1:10 split

# OPUS - 2016-11-01-2026-11-01 - HU0000110226
# 2007.08.24 1:4 split
# 2009.08.18 8:1 reverse split


# ELMŰ - 2016-11-01-2018-03-18



# ÉMÁSZ - 2016-11-01-2019-03-17
# RÁBA - 2016-11-01-2019-03-17
# MBHJB - 2016-11-01-2020-03-22
# MBHBANK - 2026-04-01-2026-11-01
# SPLUS - 2026-04-01-2026-11-01
# GRANIT - 2025-04-01-2026-11-01
# DELTA - 2023-03-20-2025-09-30
# ALTEO - 2021-03-22-2026-11-01
# MASTERPLAST - 2021-03-22-2026-11-01
# AKKO - 2016-11-01-2017-09-17; 2020-09-21-2023-09-17
# 4IG - 2019-03-18-2026-11-01
# AUTOWALLIS - 2019-03-18-2026-11-01
# BIF - 2019-03-18-2020-09-20; 2023-09-18-2024-09-22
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