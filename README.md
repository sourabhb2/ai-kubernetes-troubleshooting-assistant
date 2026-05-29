# AI Kubernetes Troubleshooting Assistant

## Overview

AI Kubernetes Troubleshooting Assistant helps DevOps engineers identify and troubleshoot Kubernetes issues using AI-powered root cause analysis.

The solution collects Kubernetes metrics and events, analyzes them using Python logic and AI models, and provides troubleshooting recommendations.

---

## Features

- Detect CrashLoopBackOff
- Detect OOMKilled
- Detect ImagePullBackOff
- Detect High CPU Usage
- Detect High Memory Usage
- AI-powered Root Cause Analysis
- Kubernetes Monitoring
- GitHub Actions CI/CD
- Terraform Infrastructure Deployment

---

## Architecture

Application
↓
Kubernetes Cluster
↓
Prometheus
↓
Python Analyzer
↓
AI Engine
↓
Root Cause Analysis

---

## Tech Stack

- Kubernetes
- Docker
- Terraform
- Python
- GitHub Actions
- Prometheus
- Grafana
- Azure AKS

---

## Project Structure

```text
terraform/
kubernetes/
ai-engine/
.github/workflows/
docs/
```

---

## Deployment

### Terraform

```bash
cd terraform

terraform init

terraform apply
```

### Kubernetes

```bash
kubectl apply -f kubernetes/
```

### Run Application

```bash
cd ai-engine

pip install -r requirements.txt

python app.py
```

---

## Example Analysis

Input:

```text
Pod Status = CrashLoopBackOff
Restart Count = 10
```

Output:

```text
Root Cause:
Application startup failure

Recommendation:
Check application logs
Verify environment variables
```

---

## Future Enhancements

- OpenAI Integration
- LangChain
- Slack Notifications
- Teams Notifications
- Automated Remediation

---

## Author

Sourabh Bhoyar
DevOps Engineer