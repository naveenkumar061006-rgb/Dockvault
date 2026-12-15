async function uploadFile() {
    const file = document.getElementById("fileInput").files[0];
    const message = document.getElementById("message");

    if (!file) {
        message.textContent = "Please select a file";
        return;
    }

    const data = new FormData();
    data.append("file", file);

    try {
        const response = await fetch("/api/upload", {
            method: "POST",
            body: data
        });

        const result = await response.json();
        message.textContent = result.message || result.error;
        loadFiles();
    } catch (error) {
        message.textContent = "Backend connection failed";
    }
}

async function loadFiles() {
    try {
        const response = await fetch("/api/files");
        const files = await response.json();

        document.getElementById("fileCount").textContent = files.length;

        const list = document.getElementById("fileList");
        list.replaceChildren();

        files.forEach(file => {
            const row = document.createElement("p");

            const link = document.createElement("a");
            link.textContent = file;
            link.href = "/api/download/" + encodeURIComponent(file);
            link.style.color = "white";

            const button = document.createElement("button");
            button.textContent = "Delete";
            button.style.marginLeft = "20px";
            button.onclick = () => deleteFile(file);

            row.append(link, button);
            list.appendChild(row);
        });
    } catch (error) {
        document.getElementById("fileList").textContent =
            "Backend unavailable";
    }
}

async function deleteFile(file) {
    if (!confirm("Delete " + file + "?")) return;

    const response = await fetch(
        "/api/delete/" + encodeURIComponent(file),
        { method: "DELETE" }
    );

    if (response.ok) {
        loadFiles();
    } else {
        alert("Delete failed");
    }
}
async function checkBackup() {
    const status = document.getElementById("backupStatus");
    const details = document.getElementById("backupDetails");

    try {
        const response = await fetch("/api/backup-status");

        if (!response.ok) throw new Error("API error");

        const data = await response.json();

        status.textContent = data.status;

        status.style.color =
            data.status === "Active" ? "#22c55e" : "#f59e0b";

        if (data.total > 0) {
            details.innerHTML = `
                Total Backups: ${data.total}<br>
                Last Backup: ${new Date(data.last_backup).toLocaleString()}<br>
                Storage: ${data.size_mb} MB<br>
                Next Backup: ~${data.next_backup}s
            `;
        } else {
            details.textContent = "Waiting for first backup";
        }

    } catch (error) {
        status.textContent = "Unavailable";
        status.style.color = "#ef4444";
        details.textContent = "Backup status API unavailable";
    }
}

checkBackup();
setInterval(checkBackup, 1000);
loadFiles();
