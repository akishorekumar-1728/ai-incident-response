const API = "http://127.0.0.1:8000";

async function analyze() {

    const analysisBox = document.getElementById("analysis");
    const tbody = document.querySelector("#table tbody");

    analysisBox.innerHTML = `
⏳ Collecting Kubernetes Logs...

📊 Collecting Metrics...

🤖 Running AI Analysis...

Please wait...
`;

    tbody.innerHTML = "";

    try {

        const response = await fetch(API + "/analyze");

        if (!response.ok) {
            throw new Error("Backend Error : " + response.status);
        }

        const data = await response.json();

        document.getElementById("total").innerText = data.total_incidents;

        let critical = 0;
        let healthy = 0;

        data.results.forEach(item => {

            let severity = "Medium";
            let badgeClass = "medium";

            if (
                item.analysis.toLowerCase().includes("critical") ||
                item.analysis.toLowerCase().includes("high")
            ) {
                severity = "Critical";
                badgeClass = "critical";
                critical++;
            }

            if (
                item.status === "Running" ||
                item.status === "Succeeded"
            ) {
                healthy++;
            }

            tbody.innerHTML += `
<tr>
    <td>${item.pod}</td>

    <td>
        <span class="status ${getStatusClass(item.status)}">
            ${item.status}
        </span>
    </td>

    <td>
        <span class="severity ${badgeClass}">
            ${severity}
        </span>
    </td>

    <td>${item.cpu}</td>

    <td>${item.memory}</td>

</tr>
`;
        });

        document.getElementById("critical").innerText = critical;

        if (document.getElementById("healthy"))
            document.getElementById("healthy").innerText = healthy;

        // AI Analysis
        if (data.results.length > 0) {

            const report = data.results[0].analysis
                .replace(/\n/g, "<br>");

analysisBox.innerHTML = `
<div class="report">

${report}

</div>
`;

        } else {

            analysisBox.innerHTML = `
<div class="success">

✅ No incidents detected.

</div>
`;

        }

        if (document.getElementById("lastscan")) {
            document.getElementById("lastscan").innerText =
                "Last Scan : " + new Date().toLocaleString();
        }

    }

    catch (error) {

        console.error(error);

        analysisBox.innerHTML = `
<div class="error">

❌ Unable to connect to backend

<br><br>

${error.message}

</div>
`;

    }

}


// Status Badge Color
function getStatusClass(status) {

    status = status.toLowerCase();

    if (status.includes("running"))
        return "running";

    if (status.includes("succeeded"))
        return "running";

    if (status.includes("pending"))
        return "pending";

    if (status.includes("imagepull"))
        return "failed";

    if (status.includes("crashloop"))
        return "failed";

    if (status.includes("error"))
        return "failed";

    return "unknown";
}


// Auto Load
window.onload = () => {

    analyze();

    setInterval(analyze, 30000);

};