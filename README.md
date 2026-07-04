# 🚀 AI Incident Response Platform

An AI-powered Kubernetes Incident Response platform that monitors Kubernetes workloads, collects logs and metrics, analyzes incidents using Google Gemini AI, visualizes metrics with Prometheus & Grafana, and provides a modern dashboard for DevOps engineers.

---

## Features

- Kubernetes Pod Monitoring
- AI Root Cause Analysis (Google Gemini)
- FastAPI REST API
- Docker Containerization
- Minikube Support
- Prometheus Metrics
- Grafana Dashboard
- Kubernetes Log Collection
- Incident Report Generation
- Beautiful Frontend Dashboard
- Fallback AI Analysis
- Email Alert Module (Extensible)

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| FastAPI | REST API |
| Docker | Containerization |
| Kubernetes (Minikube) | Container Orchestration |
| Prometheus | Monitoring |
| Grafana | Visualization |
| Google Gemini AI | Incident Analysis |
| SQLite | Incident Storage |
| HTML/CSS/JavaScript | Frontend |

---

# Architecture

```
                Kubernetes Cluster
                       │
          ┌────────────┴────────────┐
          │                         │
     Pod Logs                 Metrics
          │                         │
          └────────────┬────────────┘
                       │
             AI Incident Engine
                       │
          ┌────────────┼────────────┐
          │            │            │
     Gemini AI     SQLite DB    Reports
          │
     FastAPI Backend
          │
     Frontend Dashboard
          │
 Prometheus → Grafana
```

---

# Project Structure

```text
AI-Incident-Response
│
├── ai/
├── backend/
├── database/
├── docker/
├── docs/
├── frontend/
├── k8s/
├── monitoring/
├── reports/
├── .env.example
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# Dashboard

## AI Incident Dashboard

![alt text](image.png)

---

## Swagger API

![alt text](image-1.png)

---

## Grafana Dashboard

![alt text](image-2.png)

---

## Prometheus Targets

![alt text](image-3.png)

---

## Kubernetes Pods

![alt text](image-5.png)

---

## Docker Containers

![alt text](image-4.png)

---

## Minikube

![alt text](image-6.png)

---

# Installation

## Clone Repository

```bash
git clone https://github.com/akishorekumar-1728/ai-incident-response.git

cd ai-incident-response
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create

```
.env
```

Example:

```env
GEMINI_API_KEY=your_api_key
DATABASE_NAME=incident.db
KUBECONFIG=/root/.kube/config
```

---

## Start Services

```bash
docker compose up -d
```

---

## Start Backend

```bash
uvicorn backend.main:app --reload
```

---

## Open

Frontend

```
http://localhost:5500
```

Swagger

```
http://127.0.0.1:8000/docs
```

Grafana

```
http://localhost:3001
```

Prometheus

```
http://localhost:9090
```

---

# API Endpoints

| Endpoint | Description |
|----------|-------------|
| / | Home |
| /health | Health Check |
| /analyze | Analyze Incidents |
| /incidents | View Incidents |
| /metrics | Prometheus Metrics |
| /k8s-metrics | Kubernetes Metrics |

---

# Future Improvements

- Slack Alerts
- Microsoft Teams Integration
- Email Notifications
- Kubernetes Auto Remediation
- Helm Chart Deployment
- Multi-Cluster Monitoring
- OpenAI Support
- AWS EKS Support

---

# Author

**A Kishore Kumar**

GitHub

https://github.com/akishorekumar-1728



---

⭐ If you like this project, give it a Star.