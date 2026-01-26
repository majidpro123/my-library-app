# Test Coverage & Quality Metrics

Berikut adalah ringkasan metrik kualitas kode dari build terakhir yang sukses.

## 1. Static Code Analysis (Pylint)
- **Tool:** Pylint
- **Target:** Direktori `app/`
- **Skor Terakhir:** `10.00/10`
- **Status:** PASS (Threshold > 5.0)

## 2. Unit Testing (Pytest)
- **Tool:** Pytest
- **Scope:** `tests/test_api.py`
- **Hasil:** 4 Passed, 0 Failed.
- **Status:** PASS

## 3. Code Coverage
- **Tool:** pytest-cov
- **Laporan:** Tersedia dalam format HTML di artifact Jenkins.
- **Ringkasan:** Test mencakup fungsi-fungsi utama API (GET, POST).