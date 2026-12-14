<<<<<<< HEAD
# Global EV Explorer (Dash on Databricks Apps)

Note: data/ev_global.csv is an **illustrative sample** (approximate IEA-style magnitudes), regenerate with `python generate_data.py`.

## 1. Run locally
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python app.py        # http://localhost:8050

## 2. Create a Git repo
    git init && git add . && git commit -m "Initial EV Dash app"
    # create an empty repo on GitHub, then:
    git remote add origin https://github.com/<you>/ev-dash-app.git
    git branch -M main && git push -u origin main

## 3. Deploy to Databricks Apps
    databricks auth login --host https://<workspace-url>
    databricks apps create ev-dash-app
    databricks sync . /Workspace/Users/<your-email>/ev-dash-app
    databricks apps deploy ev-dash-app --source-code-path /Workspace/Users/<your-email>/ev-dash-app
(Alternative: add the GitHub repo as a Git folder in the workspace and point --source-code-path at it.)

## 4. Stretch ideas
- Load CSV into a Unity Catalog table (main.ev.ev_global), set DATA_SOURCE=uc (see data_access.py)
- Add a SQL warehouse resource to the app and grant the app's service principal SELECT
- Add forecasting tab, dcc.Store caching, CI/CD with Azure DevOps or GitHub Actions
=======
# ev-dash-app
>>>>>>> a17a1be8317793a379783be9f24f09c2a065d321
