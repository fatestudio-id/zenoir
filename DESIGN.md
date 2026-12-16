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
5. **Tanpa pelacak.** Tidak ada CDN pihak ketiga, font eksternal, atau analitik. Semua aset di `docs/`.

## 2. Identitas visual

- Suasana: **malam yang tenang**. Bagian skenario memakai panggung navy gelap (HP yang tenang di malam hari);
  bagian teks memakai latar krem terang (tema terang) atau navy (tema gelap).
- Warna studio: navy `#11132A`, krem `#F5F1E8`, aksen `#FF8A5B`. Aksen Z-Message: `#00BB77`.
- Logo: `docs/icon.svg` (tema gelap) dan `docs/glyph-black.svg` (tema terang); jangan diubah.

### Token warna

| Token | Terang | Gelap | Pakai untuk |
|---|---|---|---|
| `--bg` | `#F5F1E8` | `#0B0D1E` | latar halaman |
| `--surface` | `#FFFDF8` | `#151833` | kartu, tabel |
| `--text` | `#11132A` | `#F3F1EA` | teks utama |
| `--muted` | `#5C5E73` | `#A3A5BC` | teks pendukung |
| `--line` | `#E4DECF` | `#262A4D` | garis dan border |
| `--accent` | `#E8693A` | `#FF8A5B` | tautan, label bagian, sorotan (oranye studio; versi terang lebih gelap agar kontras ≥ 4.5:1) |
| `--sms` | `#008F5C` | `#00BB77` | semua hal tentang Z-Message |
| `--danger` | `#D93A49` | `#FF5C6C` | panggilan ditolak, peringatan penipuan |
| `--ok` | `#1E8E3E` | `#5FD38A` | kontak aman, lolos |
| `--stage` | `#11132A` | `#070816` | panggung skenario (selalu gelap di dua tema) |

Teks di atas `--stage` selalu terang (`#F3F1EA`), apa pun temanya.

### Tipografi

- Font: **Plus Jakarta Sans** (variable, OFL, buatan Tokotype Jakarta), self-host di `docs/fonts/`.
  Cadangan: `system-ui`.
- H1: `clamp(2.4rem, 6vw, 4.2rem)`, berat 700, `letter-spacing: -.03em`, `line-height: 1.05`.
- H2: `clamp(1.9rem, 4.2vw, 3rem)`, berat 700, dua baris pendek (pakai `<br>` hanya di desktop bila perlu;
  `text-wrap: balance`).
- Label bagian (eyebrow): 0.78rem, huruf kapital, `letter-spacing: .14em`, warna `--accent` (atau `--sms`
  untuk bagian SMS).
- Isi: 1.05–1.15rem, `line-height: 1.6`, `--muted`, lebar maksimal 34rem.
- Angka dan nomor telepon di mockup: `font-variant-numeric: tabular-nums`.

### Bentuk

- Radius: kartu 1.25rem, panggung 2rem, pill 99px, HP 2.4rem.
- Tombol utama: pill, latar `--accent`, teks navy `#11132A`, berat 700. Tombol kedua: outline `--line`.
- Bayangan hanya pada HP dan kartu yang "melayang" di atas panggung.

## 3. Struktur halaman

Urutan tetap; tiap bagian: eyebrow → H2 → satu kalimat → ilustrasi.

1. **Header**: logo + nama, navigasi (Fitur, SMS, Premium, FAQ), tombol bahasa ID/EN. Lengket di atas,
   latar semi-transparan dengan blur.
2. **Hero**: H1 manfaat, satu kalimat, tombol "Ikut uji coba" + meta (Android 10+, gratis, Premium opsional),
   dua HP (Zenoir Guard dan Z-Message) di panggung.
3. **MAIN TENANG**: skenario game (pemblokir biasa vs Zenoir Guard).
4. **SATU PREFIX**: satu aturan menangkap satu rentang; kontak tetap lolos.
5. **SMS PALSU**: SMS mengaku bank → peringatan Z-Message → karantina (Premium).
6. **OTOMATIS**: deteksi nomor berulang dan kelompok prefix → saran aturan.
7. **Fitur lain**: grid kecil (tolak/bisukan, blokir dari kontak, log & statistik, CSV, cadangan aturan).
8. **Gratis vs Premium**: tabel tiga kolom (Tamu, Basic, Premium) sesuai `AccountScreen.kt`, harga Solo.
9. **Privasi**: tiga poin pendek.
10. **FAQ**: `<details>` asli.
11. **Ikut uji coba**: langkah bergabung ke pengujian tertutup (Google Group → opt-in Play → pakai 14 hari).
    Setelah rilis produksi diganti tombol Google Play.
12. **Footer**: tautan hukum, catatan bahwa layar adalah ilustrasi dengan nomor dan bank fiktif.

## 4. Animasi

- **Pemicu**: satu `IntersectionObserver` menambah kelas `.play` saat panggung ≥ 35% terlihat. Animasi CSS
  (keyframes) berjalan **sekali** lalu berhenti di keadaan akhir; tombol kecil "Putar ulang" mengulanginya.
  Tidak ada animasi berulang tanpa henti di panggung (WCAG 2.2.2).
- **Muncul saat scroll** (eyebrow, judul, kartu): `opacity` + `translate`, 600ms, `cubic-bezier(.2,.7,.2,1)`,
  bertahap lewat `--i` (indeks anak) × 70ms.
- **Hanya `opacity`, `transform`/`translate`/`scale`, dan `clip-path`** agar tetap di compositor.
- **Gerak dikurangi**: semua animasi hanya di dalam `@media (prefers-reduced-motion: no-preference)`.
  Tanpa itu, elemen langsung tampil di keadaan akhir dan tombol "Putar ulang" disembunyikan.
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
- Kontras teks ≥ 4.5:1 di dua tema. Fokus terlihat (`:focus-visible` outline 2px `--accent`).
- Target sentuh ≥ 44px. Navigasi header disembunyikan di HP kecuali tombol bahasa; bagian dijangkau dengan scroll.
