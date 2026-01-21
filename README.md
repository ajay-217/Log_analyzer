# HCL Log Intelligence Portal

An enterprise-style web application to analyze large server log files and generate actionable insights for IT Operations.

## Features
- Secure log file upload
- Graceful handling of corrupted entries
- Error code frequency analysis
- Top IP address detection
- Visual error distribution
- Persistent database storage
- Audit logging
- Unit testing

## Tech Stack
- Backend: FastAPI (Python)
- Frontend: HTML, CSS, Bootstrap, JavaScript
- Database: SQLite
- Analytics: Pandas
- Visualization: Matplotlib
- Testing: Pytest

## Security
- API key-based access control
- File type validation
- Exception-safe processing
- Execution logging

## How to Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
