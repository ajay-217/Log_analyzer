import pandas as pd
from collections import Counter

def analyze_logs(parsed_logs):
    df = pd.DataFrame(parsed_logs)

    if df.empty:
        return {
            "total_requests": 0,
            "total_errors": 0,
            "error_frequency": {},
            "top_ips": {}
        }

    df["status"] = df["status"].astype(int)

    total_requests = len(df)
    error_df = df[df["status"] >= 400]
    total_errors = len(error_df)

    error_frequency = error_df["status"].value_counts().to_dict()

    # FAST top 5 IPs
    top_ips = dict(Counter(error_df["ip"]).most_common(5))

    return {
        "total_requests": total_requests,
        "total_errors": total_errors,
        "error_frequency": error_frequency,
        "top_ips": top_ips
    }
