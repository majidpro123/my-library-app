# ==========================================
# STAGE 1: Builder (Untuk install dependency)
# ==========================================
FROM python:3.9-slim as builder

# Set folder kerja
WORKDIR /app

# Copy file requirements saja dulu (agar caching layer docker optimal)
COPY requirements.txt .

# Install library ke folder khusus (/install)
# --no-cache-dir: agar tidak menyimpan cache pip (menghemat size)
# --prefix=/install: install ke folder kustom
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ==========================================
# STAGE 2: Runtime (Image Akhir)
# ==========================================
FROM python:3.9-slim

WORKDIR /app

# Copy library yang sudah di-install dari Stage 1
COPY --from=builder /install /usr/local

# Copy kode aplikasi kita
COPY app ./app

# Expose port yang digunakan Gunicorn
EXPOSE 8000

# Jalankan aplikasi menggunakan Gunicorn (Production Server)
# -w 4: gunakan 4 worker
# -b 0.0.0.0:8000: binding ke port 8000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "app.main:app"]