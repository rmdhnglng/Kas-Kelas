# Kas Kelas: serah terima proyek

Tempel atau unggah file ini ke AI lain bersama isi zip.

## Instruksi untuk AI
Kamu melanjutkan aplikasi kas kelas berbahasa Indonesia untuk bendahara. Baca file ini dulu.
Pertahankan bahasa Indonesia, gaya bersih bertema biru, dan data pengguna yang sudah ada.

## Isi
- `src/app.html`: aplikasi Android (versi 3.9.2). Satu file berisi HTML, CSS, JS.
- `src/index.html`: pemuat. Menjalankan kode tempelan (localStorage `kas-kode`), kalau tidak ada membuka app.html.
- `src/icon.png`: ikon.
- `build/buat_apk.py` dan `build/dex.py`: merakit APK tanpa Android SDK. Manifest, DEX, dan tanda tangan v2 ditulis langsung dengan Python.
- `build/cek_apk.py`: memeriksa tanda tangan.
- `web/Kas_Kelas.html`: versi web (2.1). `web/pwa/`: versi PWA. Keduanya belum punya notifikasi.

## Membuat APK
Butuh Python 3 dan paket `cryptography`.

    SANDI_KUNCI=sandi python3 build/buat_apk.py
    python3 build/cek_apk.py Kas-Kelas.apk

`kunci-kas-kelas.p12` disimpan terpisah oleh pemilik. Taruh di folder utama hanya di komputer sendiri.
Jangan buat kunci baru: APK baru tidak bisa menimpa yang lama dan data hilang jika aplikasi dihapus.

## Aturan update
- Nama file hasil selalu `Kas-Kelas.apk` dan `Proyek-Kas-Kelas.zip`, tanpa nomor versi. Versi hanya diubah di dalam aplikasi.
- Naikkan `versionCode` dan `versionName` di `buat_apk.py`, serta `VERSI`, `TANGGAL`, `FITUR` di app.html.
- Package: `id.kaskelas.app`. minSdk 26, targetSdk 34.
- Perubahan HTML/JS saja: kirim app.html untuk dipilih di Atur, Update aplikasi (bisa juga ditempel).
- Kode tempelan harus diawali `<!doctype html>`, diakhiri `</html>`, memuat `kas-coba` dan `id="pasangkode"`.
- Perubahan Java/Android: ubah `dex.py` atau bangun ulang dengan Android Studio (WebView, kunci dan package yang sama).

## Data (localStorage)
- `kas`: daftar {id, jenis: masuk|keluar, jumlah, ket, tgl: YYYY-MM-DD, sid?}
- `kas-set`: {kelas, iuran, siswa: [{id, nama}]}
- `kas-tampil`, `kas-notif`, `kas-cadang`, `kas-versi`, `kas-kode`, `kas-coba`
- Cadangan: {aplikasi: "kas-kelas", pengaturan, transaksi}

## Jembatan Android (window.Android)
- `jadwal(judul, isi, mulaiMs, selangMs)`, `batal()`, `tes(judul, isi)`

## Status
- Diuji di browser: catat, cadangan, pulihkan, tempel kode, tombol notifikasi (dengan jembatan tiruan).
- APK belum diuji di HP oleh pembuatnya. Versi pertama layar putih; 2.3 menambah WebViewClient sebagai perbaikan.
- Pengingat tidak dijadwalkan ulang setelah restart sampai aplikasi dibuka.
