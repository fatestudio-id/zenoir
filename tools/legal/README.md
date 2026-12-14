# Halaman hukum situs

Sumber teks dan generator untuk `docs/privasi`, `docs/hapus-akun`, `docs/ketentuan` (Indonesia) dan
`docs/privacy`, `docs/delete-account`, `docs/terms` (Inggris).

- Ubah teks di `privasi.html`, `hapus-akun.html`, atau `ketentuan.html`. Tiap berkas berisi
  `<div lang="id">` dan `<div lang="en">`; perbarui keduanya dan tanggal "Berlaku sejak / Effective".
- Bangun ulang dari akar repo: `python3 tools/legal/pages.py tools/legal docs`.
- Pratinjau: `python3 -m http.server -d docs 8080`, lalu commit `tools/legal` dan `docs` bersama.

Jangan edit HTML hasil di `docs/` langsung; perubahan akan tertimpa saat dibangun ulang.
