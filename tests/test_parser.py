from app.services.parser import parse_log_file
from app.services.analyzer import analyze_logs
import tempfile
import os

def test_parse_log_file_valid_and_invalid_lines():
    content = """
2024-01-01 10:00:00 192.168.1.1 GET /home 200
2024-01-01 10:00:01 192.168.1.2 GET /login 404
INVALID LOG LINE
"""

    with tempfile.NamedTemporaryFile(delete=False, mode="w") as f:
        f.write(content)
        temp_path = f.name

    parsed = parse_log_file(temp_path)
    os.unlink(temp_path)

    assert len(parsed) == 2
    assert parsed[0]["ip"] == "192.168.1.1"
    assert parsed[1]["status"] == "404"


def test_analyze_logs_basic():
    sample_logs = [
        {"ip": "1.1.1.1", "status": "404"},
        {"ip": "1.1.1.1", "status": "500"},
        {"ip": "2.2.2.2", "status": "404"},
    ]

    result = analyze_logs(sample_logs)

    assert result["total_requests"] == 3
    assert result["total_errors"] == 3
    assert result["error_frequency"][404] == 2
    assert result["error_frequency"][500] == 1
