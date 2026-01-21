from fastapi import Header, HTTPException, Query

API_KEY = "hcl-hackathon-2026"

def verify_api_key(
    x_api_key: str | None = Header(default=None),
    api_key: str | None = Query(default=None)
):
    """
    Allows API key via:
    - Header (X-API-KEY) → for APIs
    - Query param (?api_key=) → for downloads
    """

    if x_api_key == API_KEY or api_key == API_KEY:
        return True

    raise HTTPException(status_code=401, detail="Invalid or missing API key")
