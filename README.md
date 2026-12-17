# ResQNet – Emergency Response Management Platform

ResQNet is a cloud-native emergency response management platform built using a microservices architecture. It provides REST APIs and a web dashboard for managing emergency incidents, rescue teams, resources, alerts, volunteers, shelters, and analytics.

## Architecture

The application consists of 12 backend microservices and one frontend dashboard.

## Technology Stack

- Cloud: AWS EC2
- Operating System: Ubuntu 24.04
- Containerization: Docker
- Container Orchestration: Kubernetes (K3s)
- Ingress Controller: Traefik
- Backend: Python, FastAPI
- Frontend: HTML, CSS, JavaScript
- Web Server: Nginx
- Version Control: Git and GitHub
- Container Registry: Docker Hub

## Microservices

| No. | Microservice | Port | Endpoint |
|---|---|---:|---|
| 1 | Incident Service | 8001 | /incidents |
| 2 | User Service | 8002 | /users |
| 3 | Location Service | 8003 | /locations |
| 4 | Rescue Team Service | 8004 | /teams |
| 5 | Resource Service | 8005 | /resources |
| 6 | Alert Service | 8006 | /alerts |
| 7 | Assignment Service | 8007 | /assignments |
| 8 | Tracking Service | 8008 | /tracking |
| 9 | Report Service | 8009 | /reports |
| 10 | Analytics Service | 8010 | /analytics |
| 11 | Shelter Service | 8011 | /shelters |
| 12 | Volunteer Service | 8012 | /volunteers |
| 13 | Frontend Dashboard | 80 | / |

## Features

- Independent REST APIs for backend services.
- Docker containerization.
- Kubernetes deployments and ClusterIP services.
- Centralized routing through Traefik Ingress.
- Responsive web dashboard.
- Dashboard integration with backend APIs.
- Docker Hub image registry.
- GitHub source code management.

## Project Structure

```text
resqnet-k12/
├── services/
│   ├── incident/
│   ├── user/
│   ├── location/
│   ├── team/
│   ├── resource/
│   ├── alert/
│   ├── assignment/
│   ├── tracking/
│   ├── report/
│   ├── analytics/
│   ├── shelter/
│   └── volunteer/
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   ├── js/app.js
│   └── Dockerfile
├── k8s/
│   ├── ingress.yaml
│   ├── frontend.yaml
│   └── backend manifests
├── .gitignore
└── README.md

## Deployment Overview

1. Provision an Ubuntu EC2 instance on AWS.
2. Install Docker, Git, and K3s.
3. Build Docker images for the microservices.
4. Push images to Docker Hub.
5. Deploy backend services to Kubernetes.
6. Deploy the frontend dashboard.
7. Configure Traefik Ingress.
8. Access the dashboard using the EC2 public IP.

## Access

Dashboard:
http://<EC2-PUBLIC-IP>/

Example API:
http://<EC2-PUBLIC-IP>/incidents

## Kubernetes Verification

```bash
kubectl get nodes
kubectl get deployments -n resqnet-k12
kubectl get pods -n resqnet-k12
kubectl get services -n resqnet-k12
kubectl get ingress -n resqnet-k12
Repository
GitHub: https://github.com/ke8thi/resqnet-k12

Docker Hub: https://hub.docker.com/u/keer24s
Disclaimer
This is an educational portfolio project using sample application data. It is not a production-ready emergency dispatch system.

## System Architecture

```mermaid
flowchart TB
    U[User / Browser]
    AWS[AWS EC2 - Ubuntu]
    T[Traefik Ingress Controller]
    F[Frontend Dashboard - Nginx]

    U --> AWS
    AWS --> T
    T -->|/| F

    T --> I[Incident Service]
    T --> US[User Service]
    T --> L[Location Service]
    T --> RT[Rescue Team Service]
    T --> R[Resource Service]
    T --> A[Alert Service]
    T --> AS[Assignment Service]
    T --> TR[Tracking Service]
    T --> RP[Report Service]
    T --> AN[Analytics Service]
    T --> SH[Shelter Service]
    T --> V[Volunteer Service]

    F -. API requests .-> T

    subgraph K3S[K3s Kubernetes Cluster]
        T
        F
        I
        US
        L
        RT
        R
        A
        AS
        TR
        RP
        AN
        SH
        V
    end
```

## Dashboard Screenshots

### Desktop View
![ResQNet Desktop Dashboard](screenshots/resqnet-desktop.png)

### Mobile View
![ResQNet Mobile Dashboard](screenshots/resqnet-mobile.png)
