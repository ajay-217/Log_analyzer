from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from fastapi.responses import FileResponse
from app.security import verify_api_key
from app.services.parser import parse_log_file
from app.services.analyzer import analyze_logs
from app.services.visualizer import (
    generate_error_distribution_chart,
    generate_severity_chart
)
import json, csv, os, traceback

router = APIRouter()

DATA_DIR = "static/data"
os.makedirs(DATA_DIR, exist_ok=True)

LATEST_JSON = f"{DATA_DIR}/latest_analysis.json"
LATEST_CSV = f"{DATA_DIR}/latest_analysis.csv"

@router.post("/api/analyze")
async def analyze_log(
    file: UploadFile = File(...),
    _: bool = Depends(verify_api_key)
):
    try:
        # Save file safely
        file_path = f"logs/{file.filename}"
        with open(file_path, "wb") as f:
            while chunk := await file.read(1024 * 1024):
                f.write(chunk)

        # Parse + analyze
        parsed, invalid = parse_log_file(file_path)
        result = analyze_logs(parsed)

        # Generate charts ONLY if errors exist
        if result["total_errors"] > 0:
            generate_error_distribution_chart(result["error_frequency"])
            generate_severity_chart(result["error_frequency"])

        # Save JSON
        with open(LATEST_JSON, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)

        # Save CSV
        with open(LATEST_CSV, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Metric", "Value"])
            writer.writerow(["Total Requests", result["total_requests"]])
            writer.writerow(["Total Errors", result["total_errors"]])

        # Extract first 20 error lines (safe sample)
        error_lines = [
       {
            "ip": log["ip"],
            "method": log["method"],
            "path": log["path"],
            "status": log["status"]
        }
        for log in parsed
        if int(log["status"]) >= 400
        ][:20]

        return {
    "analysis": result,
    "invalid_lines": invalid[:10],
    "error_lines": error_lines
}

    except Exception as e:
        print("ANALYSIS ERROR:")
        traceback.print_exc()
        raise HTTPException(
            status_code=500,
            detail="Internal error during log analysis"
        )

@router.get("/api/latest")
def latest(_: bool = Depends(verify_api_key)):
    if not os.path.exists(LATEST_JSON):
        return {"total_requests": 0, "total_errors": 0, "top_ips": {}}

    with open(LATEST_JSON, encoding="utf-8") as f:
        return json.load(f)

@router.get("/api/download/json")
def download_json(_: bool = Depends(verify_api_key)):
    return FileResponse(LATEST_JSON, filename="log_analysis.json")

@router.get("/api/download/csv")
def download_csv(_: bool = Depends(verify_api_key)):
    return FileResponse(LATEST_CSV, filename="log_analysis.csv")
