# 🐳 DockVault

### Dockerized File Storage & Automated Backup System

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask)
![Nginx](https://img.shields.io/badge/Nginx-009639?style=for-the-badge&logo=nginx)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

## 📌 Project Overview

DockVault is a containerized file storage and automated
backup system built using Docker and Docker Compose.

It demonstrates practical DevOps concepts including
container orchestration, persistent storage, network
isolation, security hardening, automated backups,
and application monitoring.

## 🏗️ System Architecture

```mermaid
flowchart TD
    U[User Browser] -->|Port 8080| N[Nginx Frontend]
    N -->|REST API| F[Flask Backend]
    F --> V[(File Storage Volume)]
    M[MySQL Database] --> D[(Database Volume)]
    V -->|Read Only| B[Alpine Backup Service]
    B --> S[(Backup Volume)]
    S -->|Read Only| F
```

## 🚀 Features

- File upload, download and deletion
- Persistent file storage
- Automated backups every 60 seconds
- Backup status monitoring
- Docker health checks
- Automatic container restart policies
- Custom Docker bridge networks
- Resource limits
- Non-root backend execution
- Read-only container filesystems
- Multi-stage Docker builds

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Docker | Containerization |
| Docker Compose | Multi-container management |
| Nginx | Frontend and reverse proxy |
| Python Flask | REST API |
| MySQL | Database infrastructure |
| Alpine Linux | Lightweight backup service |
| HTML, CSS, JavaScript | User interface |
| Trivy | Vulnerability scanning |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
DockVault/
├── frontend/
├── backend/
├── database/
├── backup/
├── screenshots/
├── compose.yaml
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation

### Prerequisites

- Docker Engine
- Docker Compose V2
- Git

### Clone Repository

```bash
git clone https://github.com/naveenkumar061006-rgb/Dockvault.git
cd Dockvault
```

### Configure Environment

```bash
cp .env.example .env
chmod 600 .env
```

Update the database passwords in `.env`.

### Create Persistent Volumes

```bash
docker volume create dockvault-files
docker volume create dockvault-db
docker volume create dockvault-backups
```

### Configure Storage Permissions

```bash
docker run --rm -v dockvault-files:/data alpine chown -R 1000:1000 /data
```

### Build and Start

```bash
docker compose up -d --build
```

### Access Application

Open http://localhost:8080

### Verify Containers

```bash
docker compose ps
```

## 🔐 Security Implementation

- Non-root backend user
- Dropped Linux capabilities
- No-new-privileges configuration
- Internal backend network
- Network-isolated backup container
- Read-only backup source
- CPU and memory limits
- Environment-based database credentials
- Localhost-only frontend port exposure

## 💾 Automated Backup System

The backup service creates compressed file archives
every 60 seconds and stores them in a persistent
Docker volume.

```bash
docker logs dockvault-backup
docker exec dockvault-backup ls -lh /backup
```

## 📊 Docker Concepts Implemented

- Images and Containers
- Dockerfiles
- Named Volumes
- Bind Mounts
- Port Mapping
- Docker Networking
- Docker Compose
- Multi-stage Builds
- Layer Caching
- Container Security
- Health Checks
- Resource Management
- Backup and Recovery

## 🔧 Troubleshooting

```bash
docker compose logs
docker compose ps -a
docker stats --no-stream
docker system df
docker compose config --quiet
```

## 🔮 Future Enhancements

- MySQL application-level integration
- User authentication
- AWS cloud deployment
- Jenkins CI/CD pipeline
- Kubernetes deployment
- Prometheus and Grafana monitoring

## 👨‍💻 Author

**Naveen Kumar**

Aspiring Cloud & DevOps Engineer

GitHub: https://github.com/naveenkumar061006-rgb
