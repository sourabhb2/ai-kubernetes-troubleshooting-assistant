# Architecture

```text
User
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
```

## Components

### Kubernetes

Runs workloads and generates events.

### Prometheus

Collects metrics.

### Python Analyzer

Reads metrics and events.

### AI Engine

Identifies probable root causes.

### Recommendation Layer

Suggests remediation steps.