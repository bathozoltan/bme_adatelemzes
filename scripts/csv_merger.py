import numpy as np
import pandas as pd

# csv_name_set = set()
# while True:
#    i = input("enter csv name to add to merger, or press enter to merge ")
#    if i == "":
#        break
#    else :
#        csv_name_set.add(i)

csv_name_set = {"mol_opus_otp_pannergy_richter_zwack_1.csv",
                "mol_opus_otp_pannergy_richter_zwack_2.csv",
                "konzum_delta_raba_mbhjb_masterplast_elmu_emasz_mbhbank_delta_granit_1.csv",
                "konzum_delta_raba_mbhjb_masterplast_elmu_emasz_mbhbank_delta_granit_2.csv",
                "akko_4ig_autowallis_bif_waberers_any_appeninn_cigpannonia_gspark_mtelekom_1.csv",
                "akko_4ig_autowallis_bif_waberers_any_appeninn_cigpannonia_gspark_mtelekom_2.csv",
                "bux_1.csv", "bux_2.csv", "alteo_splus_1.csv", "alteo_splus_2.csv"}

df_list = []
for i in csv_name_set:
    df_list.append(pd.read_csv("./data/raw/" + i, ))

df_merged = pd.concat(df_list, axis=0)

df_merged["Date"] = pd.to_datetime(df_merged["Date"],
                                   format = "%d.%m.%Y.",
                                   errors = "coerce")

df_merged = df_merged.set_index(["Name", "Date"])

df_merged = df_merged.sort_index()

df_merged.to_csv("./data/processed/merged.csv")