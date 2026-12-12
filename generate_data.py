"""Builds data/ev_global.csv - ILLUSTRATIVE sample modelled on approximate IEA Global EV Outlook
magnitudes (2023 anchors + adoption curve). Good for practice, NOT for citation."""
import pandas as pd

# country: (iso3, region, 2023 EV sales (k), 2023 EV share %, BEV ratio of EVs, 2023 public chargers (k))
C = {
 "China": ("CHN","Asia Pacific",8100,38,.70,2700), "United States": ("USA","North America",1400,9.5,.78,190),
 "Germany": ("DEU","Europe",880,24,.58,110), "United Kingdom": ("GBR","Europe",470,24,.75,55),
 "France": ("FRA","Europe",510,23,.70,130), "Norway": ("NOR","Europe",120,93,.88,28),
 "Netherlands": ("NLD","Europe",150,35,.72,150), "Sweden": ("SWE","Europe",140,60,.60,40),
 "India": ("IND","Asia Pacific",80,2,.95,12), "Canada": ("CAN","North America",190,12,.72,25),
 "Japan": ("JPN","Asia Pacific",100,3,.70,40), "South Korea": ("KOR","Asia Pacific",160,11,.88,330),
 "Brazil": ("BRA","Latin America",60,2.5,.40,5), "Australia": ("AUS","Oceania",100,9,.82,6),
}
CURVE = [.03,.05,.09,.15,.22,.35,.60,.80,1.0]          # 2015..2023 adoption ramp
NORWAY = [.32,.40,.50,.60,.75,.85,.92,.96,1.0]
rows = []
for name,(iso,reg,s23,sh23,bev,ch23) in C.items():
    market = s23 / (sh23/100)                          # total car market (k), held constant
    f = NORWAY if name=="Norway" else CURVE
    stock = 0
    for i,y in enumerate(range(2015,2024)):
        share = sh23*f[i]; sales = market*share/100; stock += sales
        for pt,r in (("BEV",bev),("PHEV",1-bev)):
            rows.append(dict(country=name, iso3=iso, region=reg, year=y, powertrain=pt,
                ev_sales_k=round(sales*r,1), ev_share_pct=round(share*r,2),
                ev_stock_k=round(stock*r,1), public_chargers_k=round(ch23*f[i]*r,2)))
pd.DataFrame(rows).to_csv("data/ev_global.csv", index=False)
print(len(rows), "rows written")
