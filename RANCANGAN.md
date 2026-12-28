# Rancangan REST API Jadwal Kuliah

![ERD](erd.png)

## Tabel

### USER
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| username | CharField | unik |
| password | CharField |  |
| role | CharField |  |

### DOSEN
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| user_id | OneToOneField | FK ke USER (satu-satu) |
| nidn | CharField | unik |
| nama | CharField |  |

### MAHASISWA
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| user_id | OneToOneField | FK ke USER (satu-satu) |
| nim | CharField | unik |
| nama | CharField |  |

### MATA_KULIAH
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| kode | CharField | unik |
| nama | CharField |  |
| sks | PositiveSmallIntegerField |  |

### RUANGAN
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| nama | CharField | unik |
| kapasitas | PositiveIntegerField |  |

### JADWAL
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| dosen_id | ForeignKey | FK ke DOSEN |
| mata_kuliah_id | ForeignKey | FK ke MATA_KULIAH |
| ruangan_id | ForeignKey | FK ke RUANGAN |
| hari | CharField |  |
| jam_mulai | TimeField |  |
| jam_selesai | TimeField |  |

### KRS
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| mahasiswa_id | ForeignKey | FK ke MAHASISWA |
| jadwal_id | ForeignKey | FK ke JADWAL |
| semester | CharField |  |

Kombinasi unik: mahasiswa, jadwal, semester

### PENGAJUAN_PERUBAHAN
| Kolom | Tipe | Keterangan |
|---|---|---|
| id | AutoField | PK |
| jadwal_id | ForeignKey | FK ke JADWAL |
| dosen_id | ForeignKey | FK ke DOSEN |
| alasan | TextField |  |
| status | CharField |  |

## Endpoint
| Method | URL | Fungsi | Login |
|---|---|---|---|
| GET | /api/{tabel}/ | daftar data | tidak |
| GET | /api/{tabel}/{id}/ | detail data | tidak |
| POST | /api/{tabel}/ | tambah | admin |
| PUT, PATCH | /api/{tabel}/{id}/ | ubah | admin |
| DELETE | /api/{tabel}/{id}/ | hapus | admin |

Nilai {tabel}: user, dosen, mahasiswa, mata-kuliah, ruangan, jadwal, krs, pengajuan-perubahan.
