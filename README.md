# Kas Kelas

Aplikasi Android untuk membantu bendahara mengelola uang kas kelas.

## Fitur
- Beberapa buku kas terpisah dengan daftar siswa bersama
- Catat uang masuk dan keluar
- Pantau iuran dan riwayat bayar siswa
- Pengingat penagihan lewat notifikasi
- Ekspor laporan ke PDF dan Excel
- Cadangkan dan pulihkan data
- Kunci PIN, mode gelap, dan warna tema

Data tersimpan di perangkat. PIN hanya mengunci layar, data tidak dienkripsi.

## Pasang
Unduh `Kas-Kelas.apk` dari halaman **Releases**. Memerlukan Android 8.0 atau lebih baru.

## Membuat APK sendiri
Butuh Python 3, paket `cryptography`, dan kunci tanda tangan milik Anda sendiri
bernama `kunci-kas-kelas.p12` di folder utama.

    SANDI_KUNCI=sandi-anda python3 build/buat_apk.py
    python3 build/cek_apk.py Kas-Kelas.apk

Jika membuat versi turunan, ganti nama paket (`id.kaskelas.app`).

## Struktur
- `src/` aplikasi Android (HTML, CSS, JavaScript)
- `build/` perakit APK
- `web/` versi web dan PWA (lebih lama, tanpa notifikasi)

## Lisensi
MIT, lihat berkas `LICENSE`.
