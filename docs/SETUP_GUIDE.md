# Panduan Instalasi dan Konfigurasi Lingkungan (Setup Guide)

## 1. Pendahuluan
Dokumen ini berfungsi sebagai panduan langkah demi langkah (*step-by-step*) untuk menyiapkan lingkungan pengembangan dan infrastruktur CI/CD dari nol. Panduan ini ditujukan untuk *System Administrator* atau *DevOps Engineer* baru yang ingin mereplikasi proyek ini.

## 2. Prasyarat Sistem (Prerequisites)
Sebelum memulai, pastikan sistem host (Laptop/Server) memenuhi spesifikasi berikut:
* **Sistem Operasi:** Windows 10/11 (dengan WSL2), Linux (Ubuntu 20.04+), atau macOS.
* **Runtime:** Docker Desktop & Docker Compose (versi terbaru).
* **Bahasa Pemrograman:** Python 3.9+ (untuk pengembangan lokal).
* **Akses:** Koneksi internet stabil untuk menarik image dari Docker Hub.

## 3. Langkah Instalasi Lokal
1.  **Clone Repository:**
    ```bash
    git clone [https://github.com/majidpro123/my-library-app.git](https://github.com/majidpro123/my-library-app.git)
    cd my-library-app
    ```
2.  **Setup Virtual Environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # atau venv\Scripts\activate di Windows
    pip install -r requirements.txt
    ```
3.  **Menjalankan Aplikasi (Mode Dev):**
    ```bash
    python app/main.py
    ```

## 4. Langkah Instalasi Infrastruktur (Jenkins & Monitoring)
Untuk menjalankan Jenkins dan Monitoring Stack, kami telah menyediakan file komposisi Docker.
1.  **Build Jenkins Image:**
    ```bash
    docker build -t custom-jenkins -f Dockerfile.jenkins .
    ```
2.  **Jalankan Stack:**
    ```bash
    docker-compose -f docker-compose-jenkins.yml up -d
    ```
3.  **Akses Layanan:**
    * Jenkins: `http://localhost:8080`
    * Grafana: `http://localhost:3000`

## 5. Landasan Teori dan Definisi Infrastruktur

### 5.1 Environment Isolation (Isolasi Lingkungan)
Salah satu masalah terbesar dalam pengembangan perangkat lunak adalah *"Dependency Hell"*, di mana aplikasi A membutuhkan library versi 1.0 sedangkan aplikasi B membutuhkan versi 2.0 di komputer yang sama.
* **Virtual Environment (venv):** Digunakan dalam proyek ini untuk mengisolasi pustaka Python tingkat proyek dari sistem operasi global.
* **Docker:** Memberikan tingkat isolasi yang lebih tinggi, mencakup sistem operasi (OS) libraries. Ini memastikan lingkungan yang bersih (*pristine environment*) setiap kali aplikasi dibangun atau dijalankan.

### 5.2 Reproducibility (Keterulangan)
Konsep *Reproducibility* menjamin bahwa siapa pun yang mengikuti panduan ini akan mendapatkan hasil yang sama persis. Hal ini dicapai melalui:
* **Dockerfile:** Mendefinisikan langkah instalasi yang eksplisit.
* **requirements.txt:** Mengunci daftar dependensi aplikasi.
Tanpa dokumentasi setup yang baik dan alat otomatisasi seperti Docker, proses *onboarding* developer baru bisa memakan waktu berhari-hari. Dengan panduan ini, waktu tersebut dipangkas menjadi hitungan menit.

### 5.3 Configuration Management
Setup guide ini juga mencakup manajemen konfigurasi. Konfigurasi tidak boleh di-*hardcode* di dalam kode program. Sebaliknya, kami menggunakan variabel lingkungan (*Environment Variables*) atau file konfigurasi eksternal (seperti `prometheus.yml`) yang dimuat (*mount*) ke dalam container. Ini memisahkan kode (*code*) dari konfigurasi (*config*), sesuai dengan prinsip *The Twelve-Factor App*.