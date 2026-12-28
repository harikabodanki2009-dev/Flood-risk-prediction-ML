import pandas as pd
weather= pd.read_csv("weather_openmeteo(4).csv", skiprows=3)
flood= pd.read_csv("flood_openmeteo(4).csv", skiprows=3)

weather["date"]=pd.to_datetime(weather["time"]).dt.date
flood["date"]=pd.to_datetime(flood["time"]).dt.date

agg_rules={}
for col in weather.columns:
    if col in ["time", "date"]:
        continue
    if "rain" in col.lower() or "precipitation" in col.lower():
        agg_rules[col]="sum"
    else:
        agg_rules[col]="mean"
daily_weather= weather.groupby("date", as_index=False).agg(agg_rules)

flood_clean= flood.drop(columns=["time"])
merged_df= pd.merge(daily_weather, flood_clean, on="date", how="inner")
merged_df= merged_df.sort_values("date").reset_index(drop=True)

rain_cols= [c for c in merged_df.columns if "rain" in c.lower() or "precipitation" in c.lower()]
for col in rain_cols:
    merged_df[f"{col}_3day_cum"]=merged_df[col].rolling(window=3, min_periods=1).sum()
    merged_df[f"{col}_7day_cum"]=merged_df[col].rolling(window=7, min_periods=1).sum()
    merged_df[f"{col}_15day_cum"]=merged_df[col].rolling(window=15, min_periods=1).sum()

merged_df.to_csv("final_flood_dataset(4).csv", index=False)
print("Done! Added cumulative rainfall columns: ",[c for c in merged_df.columns if "cum" in c])
print(merged_df.head())