const API_BASE = window.location.origin;

const services = {
    incidents: { url: "/incidents", container: "incident-data", count: "incident-count" },
    teams: { url: "/teams", container: "team-data", count: "team-count" },
    resources: { url: "/resources", container: "resource-data", count: "resource-count" },
    alerts: { url: "/alerts", container: "alert-data" },
    volunteers: { url: "/volunteers", container: "volunteer-data", count: "volunteer-count" },
    shelters: { url: "/shelters", container: "shelter-data" },
    analytics: { url: "/analytics", container: "analytics-data" }
};

function getRows(data) {
    if (Array.isArray(data)) return data;

    if (data && typeof data === "object") {
        for (const key of ["data", "items", "results", "incidents", "teams",
            "resources", "alerts", "volunteers", "shelters"]) {
            if (Array.isArray(data[key])) return data[key];
        }
    }

    return data && typeof data === "object" ? [data] : [];
}

function formatLabel(value) {
    return String(value)
        .replace(/[_-]/g, " ")
        .replace(/\b\w/g, char => char.toUpperCase());
}

function displayValue(value) {
    if (value === null || value === undefined) return "—";
    if (typeof value === "object") return JSON.stringify(value);
    return String(value);
}

function renderTable(rows, container) {
    if (!rows.length) {
        container.innerHTML = '<p class="empty-state">No records available.</p>';
        return;
    }

    const columns = [...new Set(
        rows.slice(0, 10).flatMap(row =>
            row && typeof row === "object" ? Object.keys(row) : []
        )
    )].slice(0, 6);

    if (!columns.length) {
        container.innerHTML = '<p class="empty-state">Data received successfully.</p>';
        return;
    }

    const table = document.createElement("table");
    table.innerHTML = `
        <thead><tr>${columns.map(c => `<th>${formatLabel(c)}</th>`).join("")}</tr></thead>
        <tbody>
            ${rows.slice(0, 10).map(row => `
                <tr>${columns.map(c => `<td>${displayValue(row[c])}</td>`).join("")}</tr>
            `).join("")}
        </tbody>
    `;

    container.replaceChildren(table);
}

function collectMetrics(data) {
    const metrics = [];
    const ignored = /(^id$|_id$|latitude|longitude|phone|mobile|timestamp|date|time|zip|postal)/i;

    function walk(value, path = "", depth = 0) {
        if (depth > 4 || metrics.length >= 12 || value === null) return;

        if (typeof value === "number" && Number.isFinite(value)) {
            const key = path.split(".").pop();
            if (key && !ignored.test(key)) {
                metrics.push({ label: formatLabel(path.replace(/\./g, " / ")), value });
            }
            return;
        }

        if (Array.isArray(value)) {
            if (value.length && value.every(item =>
                typeof item === "number" && Number.isFinite(item)
            )) {
                value.slice(0, 6).forEach((item, index) => {
                    metrics.push({
                        label: `${formatLabel(path)} ${index + 1}`,
                        value: item
                    });
                });
            } else if (value.length && typeof value[0] === "object") {
                walk(value[0], path ? `${path}.records` : "Records", depth + 1);
            }
            return;
        }

        if (typeof value === "object") {
            Object.entries(value).forEach(([key, child]) => {
                if (metrics.length < 12) {
                    walk(child, path ? `${path}.${key}` : key, depth + 1);
                }
            });
        }
    }

    walk(data);
    return metrics;
}

function renderAnalytics(data, container) {
    const metrics = collectMetrics(data);

    if (!metrics.length) {
        const records = getRows(data).length;
        container.innerHTML = `
            <div class="analytics-empty">
                <div class="analytics-empty-icon">▥</div>
                <h3>Analytics data connected</h3>
                <p>The analytics API responded successfully, but it did not return numeric metrics for visualization yet.</p>
                <div class="analytics-record-count">${records} data record(s) received</div>
            </div>
        `;
        return;
    }

    const max = Math.max(...metrics.map(m => Math.abs(m.value)), 1);

    const cards = metrics.map((metric, index) => `
        <div class="analytics-card">
            <div class="analytics-card-top">
                <span class="analytics-number">0${index + 1}</span>
                <span class="analytics-card-dot"></span>
            </div>
            <div class="analytics-value">${metric.value.toLocaleString()}</div>
            <div class="analytics-label">${metric.label}</div>
        </div>
    `).join("");

    const bars = metrics.slice(0, 8).map(metric => {
        const percentage = Math.max(2, Math.abs(metric.value) / max * 100);
        return `
            <div class="chart-row">
                <div class="chart-label">${metric.label}</div>
                <div class="chart-track">
                    <div class="chart-bar" style="width:${percentage}%"></div>
                </div>
                <div class="chart-value">${metric.value.toLocaleString()}</div>
            </div>
        `;
    }).join("");

    container.innerHTML = `
        <div class="analytics-overview">
            <div class="analytics-heading">
                <div>
                    <span class="eyebrow">DATA INTELLIGENCE</span>
                    <h3>Performance Overview</h3>
                </div>
                <span class="analytics-live"><i></i> API CONNECTED</span>
            </div>

            <div class="analytics-metrics">${cards}</div>

            <div class="chart-panel">
                <div class="chart-heading">
                    <div>
                        <h3>Metrics Distribution</h3>
                        <p>Visual representation of available API metrics</p>
                    </div>
                    <span class="chart-badge">LIVE DATA</span>
                </div>
                <div class="chart-list">${bars}</div>
            </div>
        </div>
    `;
}

async function loadService(name, config) {
    const container = document.getElementById(config.container);
    if (!container) return;

    try {
        const response = await fetch(`${API_BASE}${config.url}`);
        if (!response.ok) throw new Error(`HTTP ${response.status}`);

        const data = await response.json();

        if (name === "analytics") {
            renderAnalytics(data, container);
            return;
        }

        const rows = getRows(data);

        if (config.count) {
            const countElement = document.getElementById(config.count);
            if (countElement) countElement.textContent = rows.length.toLocaleString();
        }

        renderTable(rows, container);

    } catch (error) {
        container.innerHTML = `<p class="error-state">Unable to load data: ${error.message}</p>`;
    }
}

async function loadDashboard() {
    await Promise.all(
        Object.entries(services).map(([name, config]) =>
            loadService(name, config)
        )
    );
}

document.addEventListener("DOMContentLoaded", () => {
    loadDashboard();
    setInterval(loadDashboard, 30000);
});
