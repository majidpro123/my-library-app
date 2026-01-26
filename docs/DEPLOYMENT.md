# Proses Deployment

Deployment dilakukan secara otomatis (Automated Deployment) melalui Jenkins Pipeline.

## Trigger
Deployment dipicu oleh event `git push` ke branch `main` (atau build manual via "Build Now").

## Tahapan Pipeline (Stages)
1. **Initialize:** Cek versi Docker dan persiapan environment.
2. **Install Dependencies:** Setup virtual environment python dan install `requirements.txt`.
3. **Code Quality:** Analisis kode menggunakan `pylint`. Minimal skor: 5.0.
4. **Unit Testing:** Menjalankan `pytest` dan generate laporan coverage.
5. **Build Image:** Membuat Docker Image dengan tag build number.
6. **Push Image:** Upload image ke Docker Hub (`majidpro123/library-app`).
7. **Deploy Staging:**
   - Hapus container lama (jika ada).
   - Jalankan `docker-compose up -d` menggunakan image terbaru.

## Verifikasi
Setelah deploy sukses, API tersedia di: `http://localhost:8000/api/books`.