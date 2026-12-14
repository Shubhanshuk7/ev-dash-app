import os
import plotly.express as px
from dash import Dash, dcc, html, Input, Output
from data_access import load_data

df = load_data()
YEARS = sorted(df.year.unique())
app = Dash(__name__, title="Global EV Explorer")
server = app.server

def card(id_, label):
    return html.Div([html.Div(label, className="lbl"), html.Div(id=id_, className="val")], className="card")

app.layout = html.Div([
    html.H2("Global EV Adoption Explorer- Analysis of Electric Vehicle Adoption Trends"),
    html.Div([
        dcc.Dropdown(sorted(df.region.unique()), multi=True, placeholder="All regions", id="region"),
        dcc.Dropdown(["BEV", "PHEV"], ["BEV", "PHEV"], multi=True, id="pt"),
        dcc.RangeSlider(int(YEARS[0]), int(YEARS[-1]), 1, value=[int(YEARS[0]), int(YEARS[-1])],
                        marks={int(y): str(y) for y in YEARS}, id="years"),
    ], className="filters"),
    html.Div([card("k1", "EV sales (k, end year)"), card("k2", "Avg EV share %"),
              card("k3", "Fleet (k, end year)"), card("k4", "Public chargers (k)")], className="cards"),
    html.Div([dcc.Graph(id="trend"), dcc.Graph(id="map")], className="row"),
    html.Div([dcc.Graph(id="bar"), dcc.Graph(id="scatter")], className="row"),
], style={"fontFamily": "sans-serif", "maxWidth": 1300, "margin": "auto", "padding": 16})

@app.callback(
    [Output(i, "children") for i in ("k1", "k2", "k3", "k4")] +
    [Output(i, "figure") for i in ("trend", "map", "bar", "scatter")],
    Input("region", "value"), Input("pt", "value"), Input("years", "value"))
def update(regions, pts, yrs):
    d = df[df.powertrain.isin(pts or [])]
    if regions: d = d[d.region.isin(regions)]
    d = d[d.year.between(*yrs)]
    end = d[d.year == yrs[1]]
    c = d.groupby(["country", "iso3", "year"], as_index=False).agg(
        sales=("ev_sales_k", "sum"), share=("ev_share_pct", "sum"),
        stock=("ev_stock_k", "sum"), chargers=("public_chargers_k", "sum"))
    ce = c[c.year == yrs[1]]
    trend = px.area(d.groupby(["year", "powertrain"], as_index=False).ev_sales_k.sum(),
                    x="year", y="ev_sales_k", color="powertrain", title="EV sales trend (k units)")
    world = px.choropleth(ce, locations="iso3", color="share", color_continuous_scale="Viridis",
                          hover_name="country", title=f"EV share of new car sales, {yrs[1]} (%)")
    bar = px.bar(ce.nlargest(10, "sales").sort_values("sales"), x="sales", y="country",
                 orientation="h", title=f"Top 10 markets by EV sales, {yrs[1]}")
    sc = px.scatter(ce, x="chargers", y="sales", size="stock", hover_name="country", log_x=True,
                    log_y=True, title="Chargers vs sales (bubble = fleet)")
    return (f"{end.ev_sales_k.sum():,.0f}", f"{ce.share.mean():.1f}", f"{end.ev_stock_k.sum():,.0f}",
            f"{end.public_chargers_k.sum():,.0f}", trend, world, bar, sc)

app.index_string = app.index_string.replace("</head>", """<style>
.filters{display:grid;gap:12px;margin-bottom:12px}.cards{display:flex;gap:12px}
.card{flex:1;background:#f4f6f8;border-radius:8px;padding:12px}.lbl{color:#666;font-size:13px}
.val{font-size:26px;font-weight:600}.row{display:flex}.row>div{flex:1}</style></head>""")

if __name__ == "__main__":
    # Databricks Apps injects DATABRICKS_APP_PORT; locally falls back to 8050
    app.run(host="0.0.0.0", port=int(os.getenv("DATABRICKS_APP_PORT", 8050)), debug=not os.getenv("DATABRICKS_APP_PORT"))
