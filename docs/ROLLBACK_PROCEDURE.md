# Prosedur Rollback

Saat ini strategi rollback dilakukan secara manual melalui Git (Revert Strategy).

## Langkah-Langkah:
1. **Identifikasi Masalah:** Jika build terbaru gagal atau aplikasi error setelah deploy.
2. **Revert Commit:** Developer melakukan revert commit yang bermasalah di lokal.
   ```bash
   git revert HEAD