/*************************************************
 * CONSTANTS
 *************************************************/
const API_KEY = "hcl-hackathon-2026";

/*************************************************
 * ERROR EXPLANATIONS (STEP 6)
 *************************************************/
const ERROR_MEANINGS = {
    400: "Bad request due to invalid syntax or parameters",
    401: "Unauthorized access attempt",
    403: "Access forbidden due to insufficient permissions",
    404: "Requested resource not found",
    500: "Internal server error indicating backend failure",
    502: "Bad gateway between services",
    503: "Service unavailable due to overload or downtime"
};

const ERROR_ACTIONS = {
    400: "Validate client request format and parameters",
    401: "Verify authentication and credentials",
    403: "Review access permissions and roles",
    404: "Check application routing or broken links",
    500: "Inspect backend logs and application stability",
    502: "Check service integrations and gateways",
    503: "Scale services or investigate downtime"
};

/*************************************************
 * HELPERS – TABLES & CARDS
 *************************************************/
function buildErrorTable(errorFrequency) {
    let rows = "";

    for (const code in errorFrequency) {
        rows += `
            <tr>
                <td>${code}</td>
                <td>${errorFrequency[code]}</td>
                <td>${ERROR_MEANINGS[code] || "Unknown error type"}</td>
                <td>${ERROR_ACTIONS[code] || "Further investigation required"}</td>
            </tr>
        `;
    }

    return `
        <h5 class="mt-4">Error Explanation Table</h5>
        <table class="table table-bordered table-striped mt-3">
            <thead class="table-dark">
                <tr>
                    <th>Error Code</th>
                    <th>Count</th>
                    <th>Meaning</th>
                    <th>Recommended Action</th>
                </tr>
            </thead>
            <tbody>${rows}</tbody>
        </table>
    `;
}
function buildInvalidLinesSection(invalidData) {
    if (!invalidData || invalidData.count === 0) {
        return `
            <div class="alert alert-success mt-4">
                No invalid or corrupted log entries were detected.
            </div>
        `;
    }

    let rows = "";
    invalidData.samples.forEach(item => {
        rows += `
            <tr>
                <td>${item.line_number}</td>
                <td><code>${item.content}</code></td>
            </tr>
        `;
    });

    return `
        <div class="card hcl-card mt-4 border-start border-4 border-danger">
            <div class="card-body">
                <h5 class="card-title">
                    Invalid / Corrupted Log Entries
                </h5>
                <p class="text-muted">
                    ${invalidData.count} invalid entries detected.
                    Showing first ${invalidData.samples.length}.
                </p>

                <table class="table table-sm table-bordered mt-3">
                    <thead class="table-light">
                        <tr>
                            <th>Line #</th>
                            <th>Content</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${rows}
                    </tbody>
                </table>
            </div>
        </div>
    `;
}

/*************************************************
 * STEP 8 – AI-STYLE EXPLANATION
 *************************************************/
function generateAIExplanation(analysis) {
    let messages = [];
    const errors = analysis.error_frequency || {};
    const totalErrors = analysis.total_errors || 0;

    if (totalErrors === 0) {
        messages.push(
            "No error responses were detected in the analyzed logs, indicating stable system behavior."
        );
    } else {
        if (errors["404"] && errors["404"] / totalErrors > 0.4) {
            messages.push(
                "A high number of 404 errors suggests broken links, invalid URLs, or outdated client requests."
            );
        }
        if (errors["500"]) {
            messages.push(
                "Server-side errors (500) indicate backend instability or unhandled exceptions requiring investigation."
            );
        }
        if (analysis.top_ips && Object.keys(analysis.top_ips).length <= 2) {
            messages.push(
                "Most errors originate from a small set of IP addresses, which may indicate misconfigured clients or automated activity."
            );
        }
    }

    messages.push(
        "Overall, the log data highlights areas where system reliability and user experience can be improved."
    );

    return messages.join(" ");
}

function buildAIExplanationCard(text) {
    return `
        <div class="card hcl-card mt-4 border-start border-4 border-primary">
            <div class="card-body">
                <h5 class="card-title">Intelligent Log Summary</h5>
                <p class="card-text mt-3">${text}</p>
            </div>
        </div>
    `;
}

/*************************************************
 * STEP 9 – SECURITY INSIGHTS
 *************************************************/
function generateSecurityInsights(analysis) {
    let insights = [];
    const errors = analysis.error_frequency || {};
    const totalErrors = analysis.total_errors || 0;
    const topIps = analysis.top_ips || {};

    if (totalErrors > 0) {
        if (errors["401"] || errors["403"]) {
            insights.push(
                "Authorization-related errors detected, which may indicate access control or authentication issues."
            );
        }
        if (errors["404"] && errors["404"] > totalErrors * 0.5) {
            insights.push(
                "Excessive 404 errors could indicate endpoint probing or incorrect routing."
            );
        }
        if (Object.keys(topIps).length <= 2) {
            insights.push(
                "A limited number of IP addresses are responsible for most errors, which may warrant further investigation."
            );
        }
    }

    if (insights.length === 0) {
        insights.push(
            "No significant security anomalies were detected in the analyzed logs."
        );
    }

    return insights;
}

function buildSecurityInsightsCard(insights) {
    const items = insights.map(i => `<li>${i}</li>`).join("");

    return `
        <div class="card hcl-card mt-4 border-start border-4 border-warning">
            <div class="card-body">
                <h5 class="card-title">Security Insights</h5>
                <ul class="mt-3">${items}</ul>
            </div>
        </div>
    `;
}

/*************************************************
 * STEP 10 – COUNT-UP ANIMATION
 *************************************************/
function animateCount(element, target) {
    const duration = 1200; // 1.2 seconds max
    const frameRate = 30;
    const totalFrames = Math.round(duration / (1000 / frameRate));
    const increment = Math.max(1, Math.floor(target / totalFrames));

    let current = 0;

    const counter = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.innerText = target;
            clearInterval(counter);
        } else {
            element.innerText = current;
        }
    }, 1000 / frameRate);
}


/*************************************************
 * LOG ANALYZER PAGE (UPLOAD)
 *************************************************/
const form = document.getElementById("uploadForm");

if (form) {
    form.addEventListener("submit", async (e) => {
        e.preventDefault();

        const resultDiv = document.getElementById("result");
        resultDiv.innerHTML =
            "<p class='text-primary'>Analyzing logs, please wait...</p>";

        const fileInput = document.getElementById("logFile");
        const formData = new FormData();
        formData.append("file", fileInput.files[0]);

        const res = await fetch("/api/analyze", {
            method: "POST",
            headers: { "X-API-KEY": API_KEY },
            body: formData
        });

        const data = await res.json();

        const errorTableHTML = buildErrorTable(data.analysis.error_frequency);
        const aiText = generateAIExplanation(data.analysis);
        const aiCardHTML = buildAIExplanationCard(aiText);
        const securityCardHTML = buildSecurityInsightsCard(
            generateSecurityInsights(data.analysis)
        );
        const invalidLinesHTML = buildInvalidLinesSection(
    data.invalid_lines
);

        resultDiv.innerHTML = `
            <h5>Summary</h5>
            <p><strong>Total Requests:</strong> ${data.analysis.total_requests}</p>
            <p><strong>Total Errors:</strong> ${data.analysis.total_errors}</p>

            ${errorTableHTML}
            ${aiCardHTML}
            ${securityCardHTML}
            ${invalidLinesHTML}


            <div class="mt-4">
                <a href="/dashboard" class="btn btn-success me-2">View Dashboard</a>

                <a href="/api/download/json?api_key=hcl-hackathon-2026" class="btn btn-outline-primary" target="_blank">
    Download JSON
</a>

<a href="/api/download/csv?api_key=hcl-hackathon-2026" class="btn btn-outline-secondary" target="_blank">
    Download CSV
</a>

            </div>
        `;
    });
}

/*************************************************
 * DASHBOARD PAGE
 *************************************************/
async function loadDashboard() {
    if (!document.getElementById("totalRequests")) return;

    const res = await fetch("/api/latest", {
        headers: { "X-API-KEY": API_KEY }
    });
    const data = await res.json();

    const totalReqEl = document.getElementById("totalRequests");
    const totalErrEl = document.getElementById("totalErrors");
    const impactEl = document.getElementById("impactArea");
    const summaryEl = document.getElementById("dashboardSummary");

    animateCount(totalReqEl, data.total_requests);
    animateCount(totalErrEl, data.total_errors);

    if (data.total_errors === 0) {
        impactEl.innerText = "System Stable";
        summaryEl.innerText =
            "No errors were detected in the analyzed logs. The system appears stable.";
    } else if (data.total_errors >= 5) {
        impactEl.innerText = "High Error Concentration";
        summaryEl.innerText =
            "Recurring errors indicate potential instability. Immediate investigation is recommended.";
    } else {
        impactEl.innerText = "Moderate Errors";
        summaryEl.innerText =
            "Some errors were observed. Monitoring and minor corrective actions are advised.";
    }
}

loadDashboard();
           