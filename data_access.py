import os, pandas as pd

def load_data() -> pd.DataFrame:
    """CSV by default. Set DATA_SOURCE=uc to read a Unity Catalog table via a SQL warehouse."""
    if os.getenv("DATA_SOURCE", "csv") == "uc":
        from databricks import sql
        from databricks.sdk.core import Config
        cfg = Config()  # picks up app service-principal creds automatically in Databricks Apps
        with sql.connect(server_hostname=cfg.host,
                         http_path=os.environ["DATABRICKS_HTTP_PATH"],
                         credentials_provider=lambda: cfg.authenticate) as conn:
            with conn.cursor() as cur:
                cur.execute(f"SELECT * FROM {os.environ['UC_TABLE']}")  # e.g. main.ev.ev_global
                return cur.fetchall_arrow().to_pandas()
    return pd.read_csv(os.path.join(os.path.dirname(__file__), "data", "ev_global.csv"))
