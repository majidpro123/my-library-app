# Laporan Pengujian dan Kualitas Kode

## 1. Ringkasan Pengujian
Dokumen ini menjelaskan metodologi pengujian otomatis yang diterapkan dalam pipeline CI/CD. Pengujian dilakukan secara berlapis (*multi-layer testing*) untuk menjamin kualitas fungsional dan keamanan aplikasi sebelum dirilis.

## 2. Cakupan Pengujian (Test Scope)

### A. Static Code Analysis (Linting)
Kami menggunakan **Pylint** untuk memverifikasi kualitas sintaks kode.
* **Target:** Folder `app/`.
* **Threshold:** Pipeline akan gagal jika skor < 5.0.
* **Hasil:** Kode saat ini memiliki skor rata-rata di atas 7.0, menunjukkan kepatuhan yang baik terhadap standar PEP-8 (Style Guide for Python Code).

### B. Security Scanning (SCA)
Kami menggunakan **Safety** untuk memindai dependensi pihak ketiga.
* **Proses:** Memeriksa `requirements.txt` terhadap database CVE yang diketahui.
* **Kebijakan:** Kerentanan kritis (*critical*) akan memblokir pipeline, sementara kerentanan *low-risk* tertentu dapat dimasukkan ke dalam daftar putih (*whitelist/ignore*) dengan justifikasi yang jelas.

### C. Unit Testing & Coverage
Kami menggunakan **Pytest** untuk pengujian fungsional.
* **Test Case 1:** *Health Check Endpoint* (`/`) - Memastikan respon HTTP 200 dan konten HTML valid.
* **Test Case 2:** *Create Book* (POST `/api/books`) - Memastikan data JSON dapat diterima dan disimpan.
* **Test Case 3:** *Get Books* (GET `/api/books`) - Memastikan data dapat diambil kembali.
* **Test Case 4:** *Invalid Input* - Memastikan aplikasi menangani input yang salah dengan respon HTTP 400.

## 3. Code Coverage
Plugin `pytest-cov` digunakan untuk mengukur cakupan kode. Saat ini, tes mencakup 100% logika utama dalam `main.py`. Laporan HTML dihasilkan secara otomatis dan diarsipkan oleh Jenkins sebagai artefak bukti kualitas.

## 4. Landasan Teori dan Definisi Kualitas Perangkat Lunak

### 4.1 Definisi Quality Gate
**Quality Gate** adalah pos pemeriksaan (*checkpoint*) dalam pipeline CI/CD yang menentukan apakah sebuah build layak untuk lanjut ke tahap berikutnya.
* Dalam proyek ini, jika Pylint menemukan terlalu banyak kesalahan (skor rendah), Quality Gate akan tertutup, dan pipeline berhenti.
* Ini mencegah akumulasi "Hutang Teknis" (*Technical Debt*)—biaya implisit dari pengerjaan ulang tambahan yang disebabkan oleh pemilihan solusi yang mudah sekarang daripada menggunakan pendekatan yang lebih baik yang akan memakan waktu lebih lama.

### 4.2 Code Coverage (Cakupan Kode)
*Code Coverage* adalah metrik yang digunakan untuk menghitung persentase baris kode yang dieksekusi saat tes otomatis berjalan.
* **Pentingnya:** Coverage yang tinggi mengurangi risiko bug tersembunyi yang tidak teruji.
* **Catatan:** Coverage 100% tidak menjamin aplikasi 100% bebas bug, tetapi coverage rendah menjamin adanya bagian aplikasi yang tidak pernah diuji.

### 4.3 Black Box vs White Box Testing
* **White Box Testing:** Penguji mengetahui struktur internal kode. *Unit Test* yang kami lakukan adalah jenis ini, karena kami menulis tes berdasarkan fungsi Python yang kami buat.
* **Black Box Testing:** Penguji tidak mengetahui struktur internal dan hanya fokus pada input dan output. *Health Check* menggunakan `curl` setelah deployment adalah bentuk pengujian *Black Box* sederhana untuk memastikan aplikasi merespon dari perspektif pengguna luar.

### 4.4 False Positives dalam Security Scanning
Dalam pemindaian keamanan otomatis (seperti `safety`), sering terjadi *False Positive*, yaitu alat mendeteksi ancaman padahal sebenarnya aman atau tidak relevan dengan konteks penggunaan kita. Oleh karena itu, kemampuan untuk melakukan *triage* (memilah) dan mengabaikan rule tertentu (seperti `-i 77680` di pipeline kita) adalah kompetensi penting dalam DevSecOps, agar keamanan tidak menjadi penghambat produktivitas (*bottleneck*).