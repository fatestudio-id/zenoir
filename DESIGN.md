# DESIGN.md: situs zenoir.fatestudio.id

Panduan desain untuk halaman depan Zenoir Guard + Z-Message (`docs/index.html`). Halaman hukum
(`docs/privasi/`, `docs/ketentuan/`, …) dibuat oleh `tools/legal/` dan mengikuti token warna yang sama.

## 1. Prinsip

1. **Tunjukkan, jangan hanya jelaskan.** Setiap fitur utama punya ilustrasi UI yang beranimasi: masalahnya
   terlihat dulu, lalu Zenoir menyelesaikannya. Paragraf maksimal dua kalimat.
2. **Cerita masalah → solusi.** Pengunjung mengenali situasinya sendiri (main game lalu terpotong telepon spam,
   SMS mengaku bank) sebelum membaca nama fitur.
3. **Hanya fitur yang sudah rilis.** Tidak ada "segera hadir" untuk fitur. Fitur yang masih di balik feature flag
   (mis. Family) tidak ditampilkan sampai dibuka untuk semua.
4. **Jujur dan tanpa merek pihak ketiga.** Contoh bank memakai nama fiktif "Bank Contoh"; nomor telepon fiktif;
   aplikasi pesaing tidak disebut ("pemblokir biasa"). Klaim harus sesuai perilaku aplikasi.
5. **Siap untuk semua Android.** Jangan menonjolkan merek HP atau OS tertentu (mis. HyperOS); cukup "Android 10
   atau lebih baru". Panduan khusus merek HP ada di dalam aplikasi.
6. **Tanpa pelacak.** Tidak ada CDN pihak ketiga, font eksternal, atau analitik. Semua aset di `docs/`.

## 2. Identitas visual

- Suasana: **sama dengan aplikasi**. Latar hitam pekat seperti tema gelap Zenoir Guard dan Z-Message, satu warna
  aksen hijau `#00BB77`. Situs selalu gelap (tidak mengikuti tema sistem).
- Warna lain hanya boleh muncul **di dalam simulasi** (panggung skenario): adegan game, peringatan merah
  penipuan, label kuning "Bisukan", dan sejenisnya. Di luar panggung hanya hitam, abu-abu, putih, dan hijau.
- Mockup HP memakai warna aplikasi: layar `#000000`, baris `#121212`, angka dan judul Z-Message hijau.
- Logo: `docs/icon.svg`, selalu ditampilkan putih (`filter: brightness(0) invert(1)`); jangan diubah berkasnya.

### Token warna

| Token | Nilai | Pakai untuk |
|---|---|---|
| `--bg` | `#000000` | latar halaman |
| `--surface` | `#121212` | kartu, tabel |
| `--text` | `#F3F5F7` | teks utama |
| `--muted` | `#8A8A8A` | teks pendukung |
| `--line` | `#262626` | garis, border panggung dan kartu |
| `--accent` | `#00BB77` | satu-satunya aksen: tombol utama (teks hitam), label bagian, tautan, centang |
| `--danger` | `#FF5C6C` | hanya di simulasi: panggilan ditolak, peringatan penipuan |
| `--stage` | `#0B0B0B` | panggung skenario, dengan garis `--line` dan cahaya hijau lembut |

### Tipografi

- Font: **Plus Jakarta Sans** (variable, OFL, buatan Tokotype Jakarta), self-host di `docs/fonts/`.
  Cadangan: `system-ui`.
- H1: `clamp(2.4rem, 6vw, 4.2rem)`, berat 700, `letter-spacing: -.03em`, `line-height: 1.05`.
- H2: `clamp(1.9rem, 4.2vw, 3rem)`, berat 700, dua baris pendek (pakai `<br>` hanya di desktop bila perlu;
  `text-wrap: balance`).
- Label bagian (eyebrow): 0.78rem, huruf kapital, `letter-spacing: .14em`, warna `--accent`.
- Isi: 1.05–1.15rem, `line-height: 1.6`, `--muted`, lebar maksimal 34rem.
- Angka dan nomor telepon di mockup: `font-variant-numeric: tabular-nums`.

### Bentuk

- Radius: kartu 1.25rem, panggung 2rem, pill 99px, HP 2.4rem.
- Tabel fitur: centang Tamu/Basic putih, centang Premium hijau.
- Tombol utama: pill, latar `--accent`, teks hitam, berat 700. Tombol kedua: gradasi CTA aplikasi `#DFE8FF` → `#FBE9F1` (`Theme.kt` `CtaGradientStart/End`), teks hitam.
  Ini satu-satunya pengecualian warna di luar simulasi, karena memang warna tombol di aplikasi.
- Bayangan hanya pada HP dan kartu yang "melayang" di atas panggung.

## 3. Struktur halaman

Urutan tetap; tiap bagian: eyebrow → H2 → satu kalimat → ilustrasi.

1. **Header**: logo + nama, navigasi (Fitur, SMS, Premium, FAQ), tombol bahasa ID/EN. Lengket di atas,
   latar semi-transparan dengan blur.
2. **Hero**: H1 manfaat, satu kalimat, tombol "Ikut uji coba" + meta (Android 10+, gratis, Premium opsional),
   dua HP (Zenoir Guard dan Z-Message) di panggung.
3. **TANPA GANGGUAN**: narasi umum (rapat, menonton, belajar, main game) dengan contoh skenario game
   (pemblokir biasa vs Zenoir Guard).
4. **SATU PREFIX**: satu aturan menangkap satu rentang; kontak tetap lolos.
5. **SMS PALSU**: SMS mengaku bank → peringatan Z-Message → karantina (Premium).
6. **OTOMATIS**: deteksi nomor berulang dan kelompok prefix → saran aturan.
7. **Fitur lain**: grid kecil (tolak/bisukan, blokir dari kontak, log & statistik, CSV, cadangan aturan).
8. **Gratis vs Premium**: tabel tiga kolom (Tamu, Basic, Premium) sesuai `AccountScreen.kt`.
   **Harga** (keputusan Fajar 2026-12-16): selama belum rilis produksi, harga hanya di FAQ "Berapa biaya aplikasinya?"
   (`#harga`: Tamu dan Basic gratis; Premium diperkenalkan sebagai fitur tambahan dengan harga bulanan
   saja plus "lebih hemat dengan langganan tahunan", tanpa angka tahunan; dibuka otomatis oleh tautan "Lihat biaya"). Setelah rilis produksi, tampilkan kartu harga di samping tabel
   (templat ada di komentar HTML di bagian Premium). Setelah Family dibuka untuk semua, kartu dilengkapi Family 4
   dan Family 8.
9. **Privasi**: tiga poin pendek.
10. **FAQ**: `<details>` asli.
11. **Ikut uji coba** (DISEMBUNYIKAN sejak 2026-12-17 dengan atribut `hidden` di `#uji` dan tombol hero, sampai tautan
    pendaftaran penguji siap; hapus kedua atribut untuk menampilkannya): langkah bergabung ke pengujian tertutup (Google Group → opt-in Play → pakai 14 hari).
    Setelah rilis produksi diganti tombol Google Play.
12. **Footer**: tautan hukum, catatan bahwa layar adalah ilustrasi dengan nomor dan bank fiktif.

## 4. Animasi

- **Pemicu**: `IntersectionObserver` menambah kelas `.play` saat panggung ≥ 35% terlihat. Animasi CSS
  (keyframes) berjalan sampai keadaan akhir.
- **Putar ulang otomatis** (keputusan Fajar 2026-12-16): panggung dengan `data-loop="<durasi ms>"` diulang selama
  terlihat: keadaan akhir ditahan 3 detik, isi memudar 0,45 detik, lalu diputar dari awal. Berhenti saat keluar
  layar. Hero tidak diulang. Setiap panggung yang diulang wajib punya tombol **Jeda/Putar** (WCAG 2.2.2); Jeda
  membekukan animasi (`animation-play-state: paused`) dan menghentikan putaran.
- **Muncul saat scroll** (eyebrow, judul, kartu): `opacity` + `translate`, 600ms, `cubic-bezier(.2,.7,.2,1)`,
  bertahap lewat `--i` (indeks anak) × 70ms.
- **Hanya `opacity`, `transform`/`translate`/`scale`, dan `clip-path`** agar tetap di compositor.
- **Gerak dikurangi**: semua animasi hanya di dalam `@media (prefers-reduced-motion: no-preference)`.
  Tanpa itu, elemen langsung tampil di keadaan akhir, tidak ada putaran ulang, dan tombol Jeda disembunyikan.
- **Tanpa JavaScript**: semua konten tampil di keadaan akhir (kelas `js` di `<html>` yang mengaktifkan
  keadaan awal tersembunyi).
- Tidak ada kedipan lebih dari tiga kali per detik. Getar dering: `rotate` kecil (±3°), maksimal 1,2 detik.

## 5. Mockup

- Dibuat dengan HTML/CSS (bukan gambar) agar tajam, ringan, dan ikut bahasa.
- Semua mockup `aria-hidden="true"` di dalam wadah `role="img"` dengan `aria-label` yang menjelaskan isinya.
- Nomor fiktif berpola `0812 3456 …`; nama kontak umum ("Ibu", "Kantor"); bank "Bank Contoh";
  domain `bankcontoh-verifikasi.xyz`.

## 6. Bahasa

- Dua bahasa dalam satu halaman: `<span lang="id">` / `<span lang="en">`, dipilih lewat
  `html[data-lang]` (tersimpan di `localStorage`, bawaan dari `navigator.language`).
- Nada: "Anda", kalimat pendek, tanpa jargon teknis di judul. Bahasa Inggris setara, bukan terjemahan kaku.

## 7. Responsif dan aksesibilitas

- Diuji di 390 px (HP) dan 1440 px. Tidak ada gulir horizontal.
- Kontras teks ≥ 4.5:1. Fokus terlihat (`:focus-visible` outline 2px `--accent`).
- Target sentuh ≥ 44px. Navigasi header disembunyikan di HP kecuali tombol bahasa; bagian dijangkau dengan scroll.
