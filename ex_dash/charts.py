import pandas as pd
import plotly.express as px

centers=pd.read_csv("data/centers.csv")
visits=pd.read_csv("data/visits.csv") 

df_merged = visits.merge(centers, on="center_id", how="left")
df_merged["date"]=pd.to_datetime(df_merged["date"])


df_merged["region"]=df_merged["region"].fillna("Unregistered")
df_merged["format"]=df_merged["format"].fillna("Unknown")
df_merged["center_name"]=df_merged["center_name"].fillna(df_merged["center_id"])
df_merged["month"]= df_merged["date"].dt.month

df_regions= (df_merged.set_index("date").groupby("region")["visits"]
             .resample("MS").sum().reset_index())
px.line(df_regions, x="date", y="visits", color="region",
        labels={"date":"","visits":"Visits", "region":"Region"}
        )

df_centers= (df_merged.groupby(["center_name","format"],as_index=False)["visits"].sum().sort_values("visits",ascending=False))

px.bar(df_centers, x="center_name", y="visits", color="format",height=300)

px.histogram(df_merged, x="avg_session_min", nbins=30)

print(df_merged["avg_session_min"].mean())

px.box(df_merged, x="format", y="visits")
