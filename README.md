\# 🚀 AKS Observability Project



\## 📌 Overview

This project demonstrates a complete observability setup on Azure Kubernetes Service (AKS) using Prometheus and Grafana.



\## 🏗️ Architecture

AKS → Prometheus → Grafana → Slack Alerts



\## ⚙️ Tech Stack

\- Azure AKS

\- Docker

\- Terraform

\- Prometheus

\- Grafana

\- Kubernetes

\- Python (Flask)



\## 📊 Features

\- Real-time metrics collection

\- Request rate (RPS) monitoring

\- Error Rate SLO (status-based)

\- Availability SLO

\- Latency monitoring

\- Slack alert integration



\## 🚨 Alerts

\- Error Rate > 5%

\- Service health monitoring

\- Real-time Slack notifications



\## 🧪 Endpoints

\- `/` → normal response

\- `/error` → simulated 500 error

\- `/metrics` → Prometheus metrics



\## 🚀 Deployment

```bash

kubectl apply -f k8s/

