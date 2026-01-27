# Prosedur Rollback dan Pemulihan Bencana

## 1. Tujuan
Dokumen ini menjabarkan langkah-langkah standar operasional (*Standard Operating Procedure*/SOP) untuk mengembalikan sistem ke kondisi stabil sebelumnya (*Rollback*) apabila deployment versi terbaru mengalami kegagalan atau bug kritis di lingkungan produksi.

## 2. Prasyarat Rollback
Strategi rollback ini dimungkinkan karena kami menerapkan:
* **Versioning Image:** Setiap build di Jenkins menghasilkan Docker Image dengan tag unik (nomor build, misal `:33`).
* **Registry Persistence:** Image lama tidak dihapus dari Docker Hub, sehingga selalu tersedia untuk diambil kembali.

## 3. Langkah-Langkah Rollback Teknis
Jika versi `:34` (terbaru) error, berikut langkah untuk kembali ke versi `:33`:

1.  **Identifikasi Versi Stabil Terakhir:**
    Cek riwayat build di Jenkins atau tag di Docker Hub untuk menemukan versi terakhir yang sukses (misal: `tag: 33`).
2.  **Update Deployment Configuration:**
    Ubah file `docker-compose.yml` pada bagian service web.
    * *Dari:* `image: majidpro123/library-app:latest` atau `:34`
    * *Menjadi:* `image: majidpro123/library-app:33`
3.  **Eksekusi Redeploy:**
    Jalankan perintah berikut di terminal server:
    ```bash
    docker-compose up -d --force-recreate
    ```
4.  **Verifikasi:**
    Lakukan *Health Check* untuk memastikan aplikasi versi lama berjalan normal.

## 4. Landasan Teori dan Definisi Manajemen Rilis

### 4.1 Konsep Rollback dalam DevOps
**Rollback** adalah tindakan mengembalikan sistem perangkat lunak ke versi sebelumnya yang diketahui berfungsi dengan baik. Kemampuan untuk melakukan rollback dengan cepat adalah indikator utama kematangan DevOps (dikenal sebagai metrik *Mean Time to Restore Service* - MTTR). Tanpa strategi rollback yang jelas, kegagalan deployment dapat menyebabkan *downtime* yang berkepanjangan.

### 4.2 Mean Time To Recovery (MTTR)
MTTR adalah rata-rata waktu yang dibutuhkan untuk memulihkan sistem dari kegagalan. Strategi kontainerisasi yang kami gunakan (Docker) secara drastis menurunkan MTTR.
* **Tradisional:** Rollback mungkin melibatkan instalasi ulang manual, menyalin file backup, dan konfigurasi ulang server (bisa berjam-jam).
* **Docker:** Rollback hanya sekadar mematikan container baru dan menyalakan container lama (hitungan detik/menit).

### 4.3 Recovery Point Objective (RPO) vs Recovery Time Objective (RTO)
Dalam perencanaan pemulihan bencana (*Disaster Recovery Planning*):
* **RTO (Recovery Time Objective):** Target waktu maksimal yang dapat ditoleransi agar sistem kembali pulih setelah bencana. Prosedur rollback ini bertujuan meminimalkan RTO.
* **RPO (Recovery Point Objective):** Target maksimal data yang boleh hilang. Karena aplikasi saat ini menggunakan *in-memory storage*, RPO belum optimal (data hilang saat restart). Namun, jika menggunakan database eksternal dengan volume Docker, RPO akan bergantung pada frekuensi backup database.

### 4.4 Blue-Green Deployment sebagai Mitigasi Risiko
Meskipun proyek ini menggunakan strategi *Recreate* (mematikan container lama lalu menyalakan yang baru), industri besar sering menggunakan **Blue-Green Deployment** untuk *Instant Rollback*.
* **Blue:** Versi lama (Live).
* **Green:** Versi baru (Testing).
Jika Green sukses, trafik dialihkan dari Blue ke Green. Jika Green gagal, trafik dikembalikan ke Blue seketika tanpa perlu *redeploy*. Prosedur manual yang kami dokumentasikan di atas adalah simulasi sederhana dari konsep ini.