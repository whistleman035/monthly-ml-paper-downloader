import pandas as pd
from pathlib import Path

def write_summary(rows, out_path):
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(rows)
    if df.empty:
        df = pd.DataFrame([{"file_name":"","download_time":"","country":"", "status":"no_data", "error":""}])
    df.to_excel(out_path, index=False)