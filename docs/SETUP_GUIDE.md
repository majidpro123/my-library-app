# Panduan Setup Lokal & CI/CD

## Prasyarat
- Docker Desktop & Git terinstall.
- Akun Docker Hub.

## 1. Setup Infrastruktur (Jenkins)
Infrastruktur dibangun menggunakan file `docker-compose-jenkins.yml` dan `Dockerfile.jenkins`.

1. Clone repository:
   ```bash
   git clone [https://github.com/majidpro123/my-library-app.git](https://github.com/majidpro123/my-library-app.git)
   cd my-library-app

2. Build dan Jalankan Jenkins:
   docker-compose -f docker-compose-jenkins.yml up -d --build

3. Akses Jenkins di http://localhost:8080.

4. Install plugin wajib: Docker, Docker Pipeline, HTML Publisher.

5. Setup Credentials di Jenkins:
   ID: docker-hub-login (Username & Password Docker Hub).