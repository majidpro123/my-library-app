# Masalah Umum & Solusi

Berikut adalah kendala yang sering terjadi selama pengembangan dan solusinya:

## 1. Docker Compose Not Found di Jenkins
**Error:** `docker-compose: not found` saat stage Deploy.
**Penyebab:** Container Jenkins official tidak membawa binary docker-compose.
**Solusi:** Membuat `Dockerfile.jenkins` custom untuk menginstall `docker-compose` binary secara manual.

## 2. Permission Denied (Docker Socket)
**Error:** `Got permission denied while trying to connect to the Docker daemon socket`.
**Solusi:** Menambahkan user `jenkins` ke grup `docker` di dalam `Dockerfile.jenkins` dan mounting `/var/run/docker.sock`.

## 3. Container Name Conflict
**Error:** `The container name "/perpustakaan-db" is already in use`.
**Penyebab:** Container dari deployment sebelumnya masih berjalan.
**Solusi:** Menambahkan perintah `docker rm -f` atau `docker-compose down` sebelum menaikkan container baru di pipeline.

## 4. API Docker API Version Mismatch
**Error:** `client version 1.41 is too old`.
**Solusi:** Update versi Docker CLI di dalam `Dockerfile.jenkins` ke versi terbaru (26.x) agar kompatibel dengan Docker Desktop Host.