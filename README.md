# KIPApp BPS API Scripts

Script Python untuk mengirim data SKP, kegiatan, dan status RK ke aplikasi KIPApp BPS melalui REST API.

## Prerequisites

- Python 3.8+
- pip install requests python-dotenv

## Setup

1. Salin `.env.example` ke `.env` dan isi nilai yang sesuai:
   ```
   API_BASE_URL=https://kipapp.bps.go.id/api/v1
   AUTH_TOKEN=token_bearer_anda
   SKPID=1311818
   ```

## Struktur File

| File | Fungsi |
|------|--------|
| `.env` | Konfigurasi environment (token, base URL, SKPID) |
| `.env.example` | Template konfigurasi tanpa nilai rahasia |
| `input.csv` | Data payload untuk SKP bulanan |
| `input-kegiatan.csv` | Data kegiatan (56 baris, di-generate) |
| `ubah-status-rk.csv` | Data RK untuk update status selesai |
| `post_bulanan.py` | POST SKP bulanan ke `/api/v1/skp/bulanan` |
| `post_kegiatan.py` | POST kegiatan ke `/api/v1/kegiatan` (skip status=FALSE) |
| `generate_csv.py` | Generate `input-kegiatan.csv` dari data kegiatan |
| `ubah-status-rk.py` | PUT status RK (isselesai=1) ke `/api/v1/skp/rk` |

## Urutan Eksekusi

### 1. Generate CSV Kegiatan
```
python generate_csv.py
```
Menghasilkan `input-kegiatan.csv` dengan 56 baris kegiatan.
Ubah `status` ke `FALSE` pada baris yang ingin dilewati.

### 2. POST SKP Bulanan
```
python post_bulanan.py
```
Mengirim 24 baris SKP dari `input.csv` ke endpoint SKP bulanan.

### 3. POST Kegiatan
```
python post_kegiatan.py
```
Mengirim kegiatan (status=TRUE) ke endpoint kegiatan.

### 4. Update Status RK
```
python ubah-status-rk.py
```
Menandai 22 RK sebagai selesai (isselesai=1).

## Mapping RK

| rkid | Keterangan |
|------|------------|
| 14093709 | Penyiapan & pengelolaan sarpras pengolahan data |
| 14093770 | Konten Media Sosial |
| 14093772 | Implementasi Nilai Berakhlak |
| 14093773 | Pemeriksaan Dokumen KSA |
| 14093774 | Pengelolaan mitra |
| 14093775 | Pemeliharaan aplikasi |
| 14093776 | Sosialisasi & coaching PEKPPP |
| 14093777 | Internalisasi Statistik Sektoral |
| 14093779 | Rapat Monitoring Capaian Kinerja |
| 14093780 | Identifikasi Narahubung Pemda |
| 14093781 | Dokumentasi Foto & Video |
| 14093782 | Pembinaan statistik sektoral |
| 14093783 | Rapat Pegawai |
| 14093784 | SPT Tahunan |
| 14093785 | Administrasi & pengarsipan dokumen |
| 14093786 | Tabel dinamis |
| 14093787 | Manajemen dokumen pengolahan data |
| 14093789 | Groundcheck UDPE |
| 14093790 | Evaluasi & pengolahan SBR/UDPE |
| 14093791 | Rapat Zona Integritas |
| 14093792 | Bukti Dukung ZI |
| 14085420 | KKD EPSS |
