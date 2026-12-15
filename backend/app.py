from flask import Flask, request, jsonify, send_from_directory
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)

UPLOAD_FOLDER = "/app/uploads"

app.config["MAX_CONTENT_LENGTH"] = 20 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return jsonify({"message": "DockVault Backend Running"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/upload", methods=["POST"])
def upload():

    if "file" not in request.files:
        return jsonify({"error": "No file selected"}), 400

    file = request.files["file"]
    filename = secure_filename(file.filename)

    if not filename:
        return jsonify({"error": "Invalid filename"}), 400

    path = os.path.join(UPLOAD_FOLDER, filename)

    if os.path.exists(path):
        return jsonify({"error": "File already exists"}), 409

    file.save(path)

    return jsonify({"message": "File uploaded successfully"})


@app.route("/files")
def files():

    return jsonify(os.listdir(UPLOAD_FOLDER))


@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(
        UPLOAD_FOLDER, filename, as_attachment=True
    )


@app.route("/delete/<filename>", methods=["DELETE"])
def delete(filename):

    if filename != secure_filename(filename):
        return jsonify({"error": "Invalid filename"}), 400

    path = os.path.join(UPLOAD_FOLDER, filename)

    if os.path.isfile(path):
        os.remove(path)
        return jsonify({"message": "File deleted successfully"})

    return jsonify({"error": "File not found"}), 404
from pathlib import Path
from datetime import datetime, timezone
import time

@app.route("/backup-status")
def backup_status():
    backups = sorted(
        Path("/app/backups").glob("files_*.tar.gz"),
        key=lambda f: f.stat().st_mtime,
        reverse=True
    )

    if not backups:
        return jsonify({
            "status": "Pending",
            "total": 0
        })

    latest = backups[0].stat().st_mtime
    age = time.time() - latest

    return jsonify({
        "status": "Active" if age < 120 else "Delayed",
        "total": len(backups),
        "last_backup": datetime.fromtimestamp(
            latest, timezone.utc
        ).isoformat(),
        "size_mb": round(
            sum(f.stat().st_size for f in backups)
            / (1024 * 1024), 2
        ),
        "next_backup": max(0, 60 - int(age))
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
