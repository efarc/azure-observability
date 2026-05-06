\# Architecture



```mermaid

flowchart LR

&#x20;   Dev\[Developer Workstation] --> GitHub\[GitHub Repository]

&#x20;   GitHub --> Pipeline\[CI/CD Pipeline]

&#x20;   Pipeline --> ACR\[Azure Container Registry]

&#x20;   ACR --> AKS\[Azure Kubernetes Service]



&#x20;   AKS --> App\[Flask App Pods]

&#x20;   App --> Metrics\[/metrics Endpoint]

&#x20;   Metrics --> Prometheus\[Prometheus]

&#x20;   Prometheus --> Grafana\[Grafana Dashboard]

&#x20;   Grafana --> Slack\[Slack Alert Notification]



&#x20;   Terraform\[Terraform] --> RG\[Azure Resource Group]

&#x20;   Terraform --> ACR

&#x20;   Terraform --> AKS

