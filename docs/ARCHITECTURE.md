# Arsitektur Pipeline & Infrastructure

## Overview
Proyek ini menggunakan arsitektur **Containerized Microservice** sederhana dengan pipeline CI/CD otomatis menggunakan Jenkins.

## Diagram Alur
1. **Source Code (GitHub):** Developer push code ke branch `main`.
2. **CI Server (Jenkins):** Mendeteksi perubahan dan menjalankan Pipeline.
3. **Build & Test:**
   - Install dependencies (Python 3.9).
   - Code Quality Analysis (Pylint).
   - Unit Testing (Pytest).
4. **Packaging:** Build Docker Image (`majidpro123/library-app`).
5. **Registry:** Push image ke Docker Hub.
6. **Deployment:** Jenkins menjalankan `docker-compose` untuk deploy container ke environment Staging.

## Komponen Infrastruktur
| Komponen | Teknologi | Deskripsi |
|---|---|---|
| **App Server** | Python Flask | API Backend Library |
| **Database** | PostgreSQL 13 | Penyimpanan data buku |
| **CI/CD** | Jenkins LTS | Server otomasi (Custom Image dengan Docker CLI & Compose) |
| **Container Engine** | Docker Desktop | Platform containerization |