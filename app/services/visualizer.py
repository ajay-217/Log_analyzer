import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import os
from app.utils.logger import logger

CHART_SIZE = (6, 4)

STATIC_PATH = "static/images"
os.makedirs(STATIC_PATH, exist_ok=True)


def generate_error_distribution_chart(error_frequency):
    codes = [str(code) for code in error_frequency.keys()]
    counts = list(error_frequency.values())

    plt.figure(figsize=CHART_SIZE)
    plt.bar(codes, counts)
    plt.title("HTTP Error Code Distribution")
    plt.xlabel("Error Code")
    plt.ylabel("Occurrences")
    plt.tight_layout()

    path = os.path.join(STATIC_PATH, "error_distribution.png")
    plt.savefig(path, dpi=120)
    plt.close()

    logger.info("Generated error distribution chart")
    return path


def generate_top_ips_chart(top_ips):
    ips = list(top_ips.keys())
    counts = list(top_ips.values())

    plt.figure(figsize=CHART_SIZE)
    plt.barh(ips, counts)
    plt.title("Top IPs Generating Errors")
    plt.xlabel("Error Count")
    plt.tight_layout()

    path = os.path.join(STATIC_PATH, "top_ips.png")
    plt.savefig(path, dpi=120)
    plt.close()

    logger.info("Generated top IPs chart")
    return path


def generate_severity_chart(error_frequency):
    client_errors = sum(
        count for code, count in error_frequency.items()
        if 400 <= int(code) < 500
    )
    server_errors = sum(
        count for code, count in error_frequency.items()
        if int(code) >= 500
    )

    labels = ["Client Errors (4xx)", "Server Errors (5xx)"]
    values = [client_errors, server_errors]

    plt.figure(figsize=CHART_SIZE)
    plt.bar(labels, values)
    plt.title("Error Severity Breakdown")
    plt.ylabel("Occurrences")
    plt.tight_layout()

    path = os.path.join(STATIC_PATH, "severity_breakdown.png")
    plt.savefig(path, dpi=120)
    plt.close()

    logger.info("Generated severity breakdown chart")
    return path
