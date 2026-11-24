# NetPulse UI Kit — Brand & Front-end handoff

Kit ini dibuat sebagai fondasi visual yang bisa benar-benar dipakai dalam dashboard monitoring jaringan. Arahnya **operations console**: graphite/slate gelap, garis pemisah yang tegas, aksen mint untuk sinyal aktif, violet hanya untuk seri pembanding, serta amber/coral yang khusus menyampaikan tingkat insiden. Tidak memakai gradient neon, glassmorphism, atau dekorasi yang tidak membantu pemantauan.

> Data pada halaman demo bersifat ilustratif, bukan data monitoring live.

## Isi paket

- `index.html` — contoh dashboard lengkap plus halaman showcase komponen. CSS dan interaksi dasar sudah disambungkan.
- `css/netpulse.css` — stylesheet mandiri: token, reset, sidebar, navbar, buttons, input, tabs, cards, KPI, chart, status, badge, tables, responsive rules, dan reduced-motion support.
- `assets/netpulse-logo.svg` — logo horizontal untuk background gelap.
- `assets/netpulse-logo-light.svg` — logo horizontal untuk background terang.
- `assets/favicon.svg` — favicon SVG.
- `assets/netpulse-mark.svg` — app icon untuk background gelap.
- `assets/netpulse-mark-light.svg` — app icon untuk background terang.
- `assets/icons/*.svg` — ikon SVG individual yang dapat dipakai di aplikasi atau dokumentasi.

## Cara menjalankan

Tidak membutuhkan Node.js, build tool, framework, atau dependensi eksternal. Ekstrak ZIP, lalu buka `index.html` di browser. Agar lebih menyerupai lingkungan aplikasi, jalankan server lokal dari folder hasil ekstrak:

```bash
# Python 3
python -m http.server 5173
```

Buka `http://localhost:5173`. CSS dihubungkan lewat `css/netpulse.css`; semua aset menggunakan jalur relatif.

## Cara memakai CSS di proyek

Salin folder `css/` dan `assets/` ke proyekmu, kemudian tambahkan stylesheet pada `<head>`:

```html
<link rel="stylesheet" href="/css/netpulse.css">
```

Kelas diberi prefix `np-` agar lebih kecil kemungkinan bertabrakan dengan Bootstrap, Tailwind utilities, atau style aplikasi yang sudah ada. Jika memakai framework, ambil token dan komponen yang relevan; jangan memasukkan dua sistem reset sekaligus tanpa mengecek dampaknya.

### Ganti tema

Tema default adalah gelap. Variabelnya berada di `:root, [data-theme="dark"]`; palet terang menimpa token pada `[data-theme="light"]`.

```html
<html lang="id" data-theme="dark">
```

Untuk mengganti tema dari JavaScript:

```js
document.documentElement.dataset.theme = 'light'; // atau 'dark'
```

Jika ingin tema pengguna persisten, simpan pilihan di `localStorage` atau preferensi akun aplikasi pada lapisan aplikasi. Demo ini sengaja tidak memaksakan penyimpanan preferensi.

## Panduan kelas utama

| Kebutuhan | Kelas |
|---|---|
| Shell aplikasi | `.np-app`, `.np-sidebar`, `.np-main` |
| Navbar atas | `.np-topbar`, `.np-breadcrumb`, `.np-search` |
| Brand / logo wordmark | `.np-brand`, `.np-brand__mark`, `.np-brand__word` |
| Item navbar/sidebar | `.np-nav`, `.np-nav__link`, `[aria-current="page"]` |
| Tombol utama | `.np-btn .np-btn--primary` |
| Tombol sekunder | `.np-btn .np-btn--secondary` |
| Tombol outline | `.np-btn .np-btn--outline` |
| Tombol quiet/text | `.np-btn .np-btn--quiet` |
| Tombol destruktif | `.np-btn .np-btn--danger` |
| Tombol ikon | `.np-btn .np-btn--icon` (wajib punya accessible label) |
| Ukuran tombol | `.np-btn--sm`, default, `.np-btn--lg` |
| Kartu umum | `.np-card`, `.np-card__head`, `.np-card__body` |
| KPI | `.np-kpi-grid`, `.np-kpi`, `.np-kpi__value` |
| Badge status | `.np-badge--success`, `--warning`, `--danger`, `--info`, `--neutral` |
| Indikator status live | `.np-status`, `.np-status--warning`, `--danger`, `--muted` |
| Form | `.np-field`, `.np-label`, `.np-input`, `.np-select`, `.np-textarea` |
| Tab | `.np-tabs`, `.np-tab`, `aria-selected="true"` |
| Tabel data | `.np-table-wrap`, `.np-table` |
| Banner informasi | `.np-alert`, `.np-alert--warning`, `.np-alert--danger` |

## Design tokens dan alasan penggunaannya

### Warna utama

| Token | Dark value | Pemakaian |
|---|---|---|
| `--np-bg` | `#0B1118` | Latar halaman; sengaja bukan hitam murni agar kontras panel tidak melelahkan. |
| `--np-sidebar` | `#0F1721` | Navigasi samping, sedikit berbeda dari latar utama. |
| `--np-surface` | `#131E2A` | Kartu dan kontrol utama. |
| `--np-surface-2` | `#182635` | Hover, input, dan permukaan tingkat kedua. |
| `--np-surface-3` | `#203244` | Permukaan aktif/terangkat; memisahkan hierarki. |
| `--np-border` | `#2A3A4B` | Separator dan outline default. |
| `--np-text` | `#EDF4F7` | Heading dan teks terpenting. |
| `--np-text-soft` | `#C0CED8` | Teks sekunder yang tetap terbaca. |
| `--np-muted` | `#8FA3B5` | Metadata, label dan hint; hindari untuk body copy yang panjang. |
| `--np-accent` | `#63E6D2` | Sinyal aktif, CTA primer, dan highlight penting. |
| `--np-violet` | `#A69BFF` | Seri data pembanding; bukan aksen dekoratif umum. |
| `--np-warning` | `#F3BD68` | State peringatan. |
| `--np-danger` | `#FF8585` | State kritis / destructive. |
| `--np-success` | `#63E6A7` | Normal, sehat, dan berhasil. |

Nilai untuk tema terang disediakan di stylesheet. Gunakan token semantik di komponen, jangan hardcode warna untuk status yang sama di banyak tempat.

### Tipografi dan bentuk

- Font stack sistem: `Inter`, system UI, Segoe UI; tidak memerlukan font download agar stabil di lingkungan offline.
- Hierarki memakai letter spacing lebih rapat pada heading dan angka KPI, sementara teks operasional tetap nyaman dibaca.
- Radius `7px`, `11px`, dan `16px` digunakan berjenjang; hindari membuat setiap elemen berbentuk kapsul.
- Jarak utama tersedia sebagai `--np-space-1` s.d. `--np-space-12`.
- Ukuran sidebar dan topbar dikendalikan `--np-sidebar-width` dan `--np-topbar-height`.

### Responsive breakpoints

- `1200px`: KPI menjadi dua kolom, sidebar sedikit lebih ramping.
- `920px`: sidebar berubah jadi off-canvas; tombol menu seluler aktif.
- `640px`: spacing dan kontrol diperkecil untuk ponsel; grid kartu menyesuaikan.
- `390px`: KPI menjadi satu kolom untuk menjaga lebar minimum.

### State dan aksesibilitas

- Gunakan `aria-current="page"` pada link navigasi aktif.
- Beri `aria-label` pada tombol ikon tanpa teks.
- Form field perlu label nyata; placeholder bukan pengganti label.
- Gunakan `aria-invalid="true"` untuk validasi gagal dan `aria-selected` pada tab aktif.
- Status selalu memakai label teks selain warna, supaya tidak mengandalkan warna saja.
- Fokus keyboard menggunakan `:focus-visible` dengan outline yang kontras.
- Gerakan transisi dihentikan/dipendekkan jika `prefers-reduced-motion: reduce` aktif.

## Integrasi logo dan ikon

Pakai logo horizontal di bagian dengan latar gelap:

```html
<img src="/assets/netpulse-logo.svg" alt="NetPulse" width="262" height="52">
<!-- Untuk latar terang, ganti menjadi /assets/netpulse-logo-light.svg -->
```

Untuk favicon atau aplikasi:

```html
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
```

Ikon demo utama ditulis sebagai inline SVG symbols agar `currentColor` mengikuti state CSS. File terpisah di `assets/icons/` dapat digunakan bila butuh aset eksternal atau ekspor ke sistem dokumentasi. Ikon menonjolkan bentuk outline, bukan emoji, agar tetap konsisten pada dashboard teknis.

## Sebelum produksi

1. Ganti data demo, tanggal, nama operator, chart, dan incident dengan respons API aktual.
2. Hubungkan tombol `Add device`, filter waktu, pencarian, notification, dan account menu ke fitur aplikasi sebenarnya. Interaksi pada contoh ini hanya demonstrasi UI.
3. Validasi ulang kontras pada teks kecil dan status saat warna tema atau nilai token diubah.
4. Tetapkan ikon, label, dan format tanggal yang sama pada seluruh layar NetPulse.
5. Jika NetPulse menggunakan Tailwind atau CSS modules, pindahkan token ke format yang sesuai, tapi pertahankan makna semantik dan state komponen.

## Canva

Kit referensi visual yang dapat diedit di Canva: [NetPulse UI Kit](https://www.canva.com/d/dLIjxzub0a-plpN). Versi HTML/CSS pada paket ini adalah implementasi frontend terpisah, bukan ekspor kode otomatis dari Canva.
