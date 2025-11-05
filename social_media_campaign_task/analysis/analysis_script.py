# analysis_script.py
# Reproduce key steps of the Social Media Campaign Performance Tracker deliverable.
# Run with: python analysis_script.py
import pandas as pd
df = pd.read_csv("data/ads_data.csv")
df["ctr"] = df["clicks"]/df["impressions"]
ad_perf = df.groupby(["ad_id","campaign"]).agg({"impressions":"sum","clicks":"sum","spend":"sum","conversions":"sum","revenue":"sum"}).reset_index()
ad_perf["ctr"] = ad_perf["clicks"]/ad_perf["impressions"]
camp_perf = ad_perf.groupby("campaign").agg({"impressions":"sum","clicks":"sum","spend":"sum","conversions":"sum","revenue":"sum"}).reset_index()
camp_perf["roi"] = (camp_perf["revenue"] - camp_perf["spend"]) / camp_perf["spend"]
print("Campaign performance summary:")
print(camp_perf[["campaign","spend","revenue","roi"]])
camp_perf.to_csv("analysis/campaign_summary.csv", index=False)
print("Saved analysis/campaign_summary.csv")