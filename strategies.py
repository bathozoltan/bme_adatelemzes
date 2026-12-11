import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#1st sprint
#eda notebook
#implementing 1st strategy (feasible) 
#adjusting dividend cost
#adjusting transaction costs
#backtesting strategy on historical timeseries


df_price = pd.read_csv("./data/merged.csv",
                 parse_dates=["Date"],
                 date_format = "%Y-%m-%d",
                 index_col=["Name", "Date"])







# KONZUM - 2017-09-18-2019-06-24 - HU0000160650
# ELMŰ - 2016-11-01-2018-03-18
# OPUS - 2016-11-01-2026-11-01 - HU0000110226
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