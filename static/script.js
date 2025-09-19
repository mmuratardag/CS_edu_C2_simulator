document.addEventListener('DOMContentLoaded', function() {
    const logContainer = document.getElementById('log-container');

    async function fetchLogs() {
        try {
            const response = await fetch('/api/logs');
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            const logs = await response.json();
            renderLogs(logs);
        } catch (error) {
            console.error("Could not fetch logs:", error);
            logContainer.innerHTML = '<p class="text-danger">Error loading logs. Check the console for details.</p>';
        }
    }

    function renderLogs(logs) {
        if (logs.length === 0) {
            logContainer.innerHTML = '<p>No activity logged yet.</p>';
            return;
        }

        let tableHtml = '<table class="table table-striped table-bordered table-sm">';
        tableHtml += '<thead class="thead-dark"><tr><th>Timestamp</th><th>Source IP</th><th>Implant ID</th><th>Data</th></tr></thead>';
        tableHtml += '<tbody>';

        logs.forEach(log => {
            tableHtml += `<tr>
                <td>${escapeHtml(log.timestamp)}</td>
                <td>${escapeHtml(log.source_ip)}</td>
                <td>${escapeHtml(log.implant_id)}</td>
                <td><pre>${escapeHtml(log.data)}</pre></td>
            </tr>`;
        });

        tableHtml += '</tbody></table>';
        logContainer.innerHTML = tableHtml;
    }

    function escapeHtml(unsafe) {
        if (unsafe === null || unsafe === undefined) {
            return '';
        }
        return unsafe.toString().replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;").replace(/'/g, "&#039;");
    }

    // Fetch logs on page load and then every 5 seconds
    fetchLogs();
    setInterval(fetchLogs, 5000);
});