from backend.core.config import APP_TITLE
from backend.services.pipeline import default_data_paths
from frontend.streamlit_app import render_app

print(APP_TITLE)
print(f"default files: {len(default_data_paths())}")
print("imports ok")
