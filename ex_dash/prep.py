import pandas as pd


centers=pd.read_csv("data/centers.csv")
visits=pd.read_csv("data/visits.csv") 

df_merged = visits.merge(centers, on="center_id", how="left")
df_merged["date"]=pd.to_datetime(df_merged["date"])


df_merged["region"]=df_merged["region"].fillna("Unregistered")
df_merged["format"]=df_merged["format"].fillna("Unknown")
df_merged["center_name"]=df_merged["center_name"].fillna(df_merged["center_id"])
df_merged["month"]= df_merged["date"].dt.month

def revenue_per_visit(data): 
    """ Calculates revenue per visit"""

    total = data["visits"].sum()
    if total==0:
        return 0.00
    else:
        return data["revenue_dkk"].sum()/total

print(revenue_per_visit(df_merged))
print(revenue_per_visit(df_merged.iloc[0:0]))

print(df_merged.groupby("region")["visits"].sum().sort_values(ascending=False))
m=df_merged.groupby("month")["visits"].sum()
print("busiest", m.idxmax(), m.max(), "quietest", m.idxmin(), m.min())