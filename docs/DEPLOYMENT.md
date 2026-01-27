### 2. File: `docs/DEPLOYMENT.md`

```markdown
# Prosedur dan Strategi Deployment

## 1. Mekanisme Deployment
Dokumen ini merinci bagaimana aplikasi *Library Management* didistribusikan dari repositori kode hingga berjalan di lingkungan produksi. Kami menggunakan strategi **Automated Deployment** menggunakan Jenkins dan Docker.

## 2. Alur Teknis Deployment
Proses deployment diatur sepenuhnya oleh script `Jenkinsfile` pada stage `Deploy Staging` dan `Deploy Production`. Langkah-langkah teknis yang terjadi adalah:

1.  **Pull Image:** Jenkins memerintahkan server untuk menarik (*pull*) image Docker terbaru dari Docker Hub (`majidpro123/library-app:latest`).
2.  **Container Re-creation:** Menggunakan perintah `docker-compose up -d --force-recreate`, container lama dimatikan dan dihapus, kemudian container baru dijalankan menggunakan image yang baru saja diunduh.
3.  **Environment Configuration:** Variabel lingkungan (Environment Variables) disuntikkan ke dalam container saat *runtime* untuk konfigurasi dinamis tanpa mengubah image.
4.  **Health Check:** Setelah container berjalan, skrip melakukan `curl` ke endpoint aplikasi. Jika responnya HTTP 200, deployment dinyatakan sukses.

## 3. Infrastruktur Deployment (Infrastructure as Code)
Kami menerapkan konsep *Infrastructure as Code* (IaC) sederhana menggunakan file `docker-compose.yml`. File ini mendefinisikan spesifikasi infrastruktur yang dibutuhkan:
* **Service Web:** Menggunakan image aplikasi Python, membatasi penggunaan memori, dan membuka port 8000.
* **Network:** Menggunakan driver `bridge` untuk komunikasi internal antar container.
* **Volume:** (Jika menggunakan database) Mendefinisikan persistensi data agar data tidak hilang saat container di-restart.

## 4. Landasan Teori dan Definisi Strategi

Berikut adalah penjelasan teoritis mengenai konsep dan strategi deployment yang relevan dalam industri perangkat lunak modern:

### 4.1 Definisi Deployment Pipeline
**Deployment Pipeline** adalah implementasi otomatis dari proses penciptaan perangkat lunak, mulai dari versi kontrol hingga ke tangan pengguna. Ini adalah manifestasi teknis dari prinsip *Continuous Delivery*. Pipeline yang baik harus memberikan visibilitas, umpan balik (*feedback*), dan kontrol kepada tim pengembang. Dalam proyek ini, pipeline tervisualisasi melalui antarmuka *Jenkins Stage View*.

### 4.2 Strategi Deployment: Recreate vs Rolling Update
Dalam proyek ini, kami menggunakan strategi **Recreate**.
* **Recreate Strategy:** Strategi di mana versi lama (V1) dimatikan sepenuhnya, lalu versi baru (V2) dinyalakan.
    * *Kelebihan:* Sederhana, tidak membutuhkan resource ganda, tidak ada masalah kompatibilitas data antara dua versi yang berjalan bersamaan.
    * *Kekurangan:* Terdapat *downtime* (waktu henti) singkat saat proses pergantian container. Cocok untuk lingkungan Staging atau aplikasi non-kritis.
* **Rolling Update (Perbandingan):** Strategi di mana instance aplikasi diganti satu per satu secara bertahap.
    * *Kelebihan:* *Zero Downtime*. Pengguna tidak merasakan gangguan.
    * *Kekurangan:* Membutuhkan orkestrator yang lebih kompleks seperti Kubernetes dan resource server yang lebih besar.

### 4.3 Immutable Infrastructure
Proyek ini mengadopsi prinsip **Immutable Infrastructure** (Infrastruktur yang Tidak Dapat Diubah).
* **Definisi:** Sebuah paradigma di mana komponen infrastruktur (server, container) diganti untuk setiap deployment baru, bukan diperbarui di tempat (*in-place update*).
* **Penerapan:** Saat kami melakukan update aplikasi, kami tidak masuk ke dalam container lalu menjalankan `git pull`. Sebaliknya, kami membuang container lama dan menggantinya dengan container baru yang dibangun dari image baru.
* **Manfaat:** Menghindari *Configuration Drift* (perbedaan konfigurasi yang tidak terdokumentasi antar server) dan mempermudah proses *rollback* ke versi sebelumnya jika terjadi kesalahan.

### 4.4 Idempotency
Sifat **Idempotency** sangat penting dalam skrip deployment. Artinya, operasi yang sama dapat diterapkan berulang kali tanpa mengubah hasil di luar aplikasi awal. Perintah `docker-compose up` bersifat idempoten; jika konfigurasi yang diinginkan sudah sesuai dengan kondisi saat ini, Docker tidak akan melakukan tindakan apa pun. Ini menjaga stabilitas sistem.