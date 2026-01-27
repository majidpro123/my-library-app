# Dokumentasi Arsitektur Sistem DevSecOps

## 1. Pendahuluan
Dokumen ini menjelaskan rancangan arsitektur sistem *Library Management App* yang dikembangkan menggunakan pendekatan DevSecOps. Tujuan utama dari arsitektur ini adalah untuk menciptakan alur pengembangan perangkat lunak yang cepat, aman, dan terotomatisasi (CI/CD) dari tahap penulisan kode hingga deployment ke lingkungan produksi.

## 2. Diagram Arsitektur High-Level
Berikut adalah visualisasi topologi sistem yang diimplementasikan:

```mermaid
graph TD
    User[Developer] -->|Push Code| Github[GitHub Repository]
    Github -->|Webhook Trigger| Jenkins[Jenkins CI Server]
    
    subgraph "CI Environment (Jenkins)"
        Jenkins -->|1. Checkout| Stage1[Source Code]
        Stage1 -->|2. Install Dep| Stage2[Dependencies]
        Stage2 -->|3. Security Scan| Stage3[Safety & Pylint]
        Stage3 -->|4. Unit Test| Stage4[Pytest Coverage]
        Stage4 -->|5. Build Image| Stage5[Docker Image]
    end
    
    Stage5 -->|Push| Registry[Docker Hub Registry]
    
    subgraph "CD Environment (Staging/Prod)"
        Registry -->|Pull Image| Server[Production Server]
        Server -->|Deploy| AppContainer[App Container]
        Server -->|Deploy| DBContainer[Database Placeholder]
    end
    
    subgraph "Monitoring Stack"
        Prometheus -->|Scrape Metrics| AppContainer
        Grafana -->|Visualize| Prometheus
    end