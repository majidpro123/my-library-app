# Monitoring & Alerting Setup

Karena keterbatasan resource, monitoring dilakukan menggunakan tools bawaan Docker dan Jenkins.

## 1. Monitoring Aplikasi (Runtime)
Menggunakan Docker Logs untuk memantau aktivitas container aplikasi:
```bash
docker logs -f perpustakaan-app
docker logs -f perpustakaan-db