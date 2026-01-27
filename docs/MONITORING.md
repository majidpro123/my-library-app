# Dokumentasi Monitoring dan Observability

## 1. Pendahuluan
Pemantauan (*Monitoring*) adalah aspek krusial dalam siklus hidup DevOps untuk memastikan ketersediaan, performa, dan keandalan sistem. Dokumen ini menjelaskan arsitektur monitoring yang diimplementasikan menggunakan Prometheus dan Grafana untuk aplikasi Perpustakaan.

## 2. Arsitektur Monitoring Stack
Kami menggunakan pendekatan *White-box Monitoring*, di mana aplikasi secara aktif mengekspos data internalnya.

### A. Data Collector: Prometheus
Prometheus bertindak sebagai *Time-Series Database*. Ia dikonfigurasi menggunakan file `prometheus.yml` untuk melakukan *scraping* (pengambilan data) dari target aplikasi setiap 5 detik.
* **Target:** `http://web:8000/metrics`
* **Fungsi:** Menyimpan data metrik seperti jumlah request HTTP, penggunaan memori Python, dan durasi proses request.

### B. Data Visualization: Grafana
Grafana terhubung ke Prometheus sebagai *Data Source*. Dashboard Grafana menampilkan panel visual untuk memudahkan analisis manusia.
* **Panel Traffic:** Menampilkan grafik garis jumlah *Requests Per Second* (RPS).
* **Panel Error Rate:** Diagram batang yang membandingkan kode status HTTP 200 (Sukses) vs 500 (Error).

## 3. Metrik Utama (Key Metrics)
Aplikasi diinstrumentasi menggunakan library `prometheus-flask-exporter`. Metrik kunci yang dipantau meliputi:
1.  **flask_http_request_total:** Counter yang menghitung total permintaan yang masuk.
2.  **flask_http_request_duration_seconds:** Histogram yang mengukur seberapa lama server memproses permintaan (Latency).
3.  **process_cpu_seconds_total:** Gauge yang mengukur penggunaan CPU oleh container.

## 4. Landasan Teori dan Definisi Umum

### 4.1 Perbedaan Monitoring dan Observability
Seringkali dianggap sama, namun memiliki perbedaan filosofis mendasar:
* **Monitoring:** Menjawab pertanyaan *"Apakah sistem saya sehat?"*. Monitoring memberi tahu Anda ketika ada sesuatu yang salah berdasarkan ambang batas (*threshold*) yang telah ditentukan sebelumnya (misalnya: CPU > 90%). Ini berfokus pada gejala (*symptoms*).
* **Observability:** Menjawab pertanyaan *"Mengapa sistem saya lambat?"*. Observability memungkinkan kita untuk mengeksplorasi data yang tidak terduga untuk memahami perilaku internal sistem yang kompleks. Sistem ini membangun pondasi observability dengan mengekspos metrik granular.

### 4.2 The Four Golden Signals (SRE Google)
Google Site Reliability Engineering (SRE) mendefinisikan empat sinyal emas yang harus dipantau dalam sistem terdistribusi:
1.  **Latency:** Waktu yang dibutuhkan untuk melayani permintaan. Latency yang tinggi (lambat) berbanding lurus dengan ketidakpuasan pengguna.
2.  **Traffic:** Ukuran seberapa besar permintaan yang membebani sistem Anda, misalnya permintaan HTTP per detik.
3.  **Errors:** Laju permintaan yang gagal, baik secara eksplisit (misal: HTTP 500), implisit (misal: HTTP 200 tapi konten salah), atau kebijakan (misal: respon > 1 detik dianggap error).
4.  **Saturation:** Seberapa "penuh" layanan Anda. Ukuran yang menekankan pada sumber daya sistem yang paling terbatas (misalnya memori atau I/O).

### 4.3 Model Pull vs Push pada Monitoring
Prometheus menggunakan model **Pull**.
* **Pull Model:** Server monitoring (Prometheus) secara aktif menghubungi aplikasi untuk mengambil data. Keuntungannya adalah konfigurasi terpusat di server monitoring dan aplikasi tidak perlu tahu lokasi server monitoring (lebih *loose coupling*).
* **Push Model:** Aplikasi mengirim data ke server monitoring. Ini biasanya digunakan dalam job *batch* singkat yang mungkin mati sebelum server monitoring sempat mengambil datanya.

### 4.4 Time-Series Database (TSDB)
Prometheus adalah contoh TSDB. Ini adalah database yang dioptimalkan untuk menyimpan pasangan (waktu, nilai). Data metrik selalu diasosiasikan dengan *timestamp* (penanda waktu). Hal ini berbeda dengan database relasional (SQL) yang dioptimalkan untuk relasi antar tabel. TSDB memungkinkan kueri yang sangat cepat untuk rentang waktu tertentu, sangat cocok untuk grafik monitoring.