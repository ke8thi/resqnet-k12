
// ResQNet API Configuration
const API_BASE = window.location.origin;

// Microservice endpoints
const services = {
    incidents: {
        url: "/incidents",
        container: "incident-data",
        count: "incident-count",
        countKey: "incidents"
    },
    teams: {
        url: "/teams",
        container: "team-data",
        count: "team-count",
        countKey: "teams"
    },
    resources: {
        url: "/resources",
        container: "resource-data",
        count: "resource-count",
        countKey: "resources"
    },
    alerts: {
        url: "/alerts",
        container: "alert-data"
    },
    volunteers: {
        url: "/volunteers",
        container: "volunteer-data",
        count: "volunteer-count",
        countKey: "volunteers"
    },
    shelters: {
        url: "/shelters",
        container: "shelter-data"
    },
    analytics: {
        url: "/analytics",
        container: "analytics-data"
    }
};

// Convert API response into rows
function getRows(data) {
    if (Array.isArray(data)) return data;

    if (data && typeof data === "object") {
        for (const key of ["data", "items", "results",
                           "incidents", "teams", "resources",
                           "alerts", "volunteers", "shelters"]) {
            if (Array.isArray(data[key])) return data[key];
        }
    }

    return null;
}

// Render API data safely
function renderData(container, data) {
    container.replaceChildren();

    const rows = getRows(data);

    if (rows && rows.length > 0) {
        const table = document.createElement("table");
        const headers = [...new Set(rows.flatMap(row =>
            row && typeof row === "object" ? Object.keys(row) : ["Value"]
        ))];

        const thead = document.createElement("thead");
        const headerRow = document.createElement("tr");

        headers.forEach(header => {
            const th = document.createElement("th");
            th.textContent = header;
            headerRow.appendChild(th);
        });

        thead.appendChild(headerRow);
        table.appendChild(thead);

        const tbody = document.createElement("tbody");

        rows.forEach(row => {
            const tr = document.createElement("tr");

            headers.forEach(header => {
                const td = document.createElement("td");
                const value = row && typeof row === "object"
                    ? row[header]
                    : row;

                td.textContent = value === undefined
                    ? "-"
                    : typeof value === "object" && value !== null
                        ? JSON.stringify(value)
                        : String(value);

                tr.appendChild(td);
            });

            tbody.appendChild(tr);
        });

        table.appendChild(tbody);
        container.appendChild(table);
        return;
    }

    const pre = document.createElement("pre");
    pre.textContent = JSON.stringify(data, null, 2);
    container.appendChild(pre);
}

// Load one microservice
async function loadService(name, config) {
    const container = document.getElementById(config.container);

    try {
        const response = await fetch(API_BASE + config.url);

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();

        renderData(container, data);

        if (config.count) {
            const rows = getRows(data);
            const count = rows
                ? rows.length
                : (typeof data.total === "number"
                    ? data.total
                    : typeof data.count === "number"
                        ? data.count
                        : "--");

            document.getElementById(config.count).textContent = count;
        }

        console.log(`${name}: API connected successfully`);

    } catch (error) {
        container.textContent = `Unable to load ${name}: ${error.message}`;
        container.classList.add("error");

        if (config.count) {
            document.getElementById(config.count).textContent = "--";
        }

        console.error(`${name}:`, error);
    }
}

// Load all dashboard services
async function loadDashboard() {
    await Promise.all(
        Object.entries(services).map(([name, config]) =>
            loadService(name, config)
        )
    );
}

// Start dashboard
document.addEventListener("DOMContentLoaded", loadDashboard);

// Refresh dashboard every 30 seconds
setInterval(loadDashboard, 30000);

