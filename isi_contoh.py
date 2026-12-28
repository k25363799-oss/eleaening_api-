"""Mengisi data contoh. Jalankan: python isi_contoh.py"""
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth.hashers import make_password
from api.models import *

AKUN = [("admin", "Admin123!", "admin"),
        ("dosen1", "Dosen123!", "dosen"),
        ("mhs1", "Mhs123!", "mahasiswa")]

user = {}
for nama, sandi, role in AKUN:
    user[role], _ = User.objects.update_or_create(
        username=nama, defaults={"role": role, "password": make_password(sandi)})

dosen, _ = Dosen.objects.get_or_create(user=user["dosen"], defaults={"nidn": "0000000001", "nama": "Dosen Contoh"})
mhs, _ = Mahasiswa.objects.get_or_create(user=user["mahasiswa"], defaults={"nim": "24650040", "nama": "Rafini"})
mk, _ = MataKuliah.objects.get_or_create(kode="TI001", defaults={"nama": "E-Learning", "sks": 3})
ruang, _ = Ruangan.objects.get_or_create(nama="Ruang 1", defaults={"kapasitas": 30})
jadwal, _ = Jadwal.objects.get_or_create(dosen=dosen, mata_kuliah=mk, ruangan=ruang, hari="Senin",
                                         defaults={"jam_mulai": "08:00", "jam_selesai": "10:30"})
Krs.objects.get_or_create(mahasiswa=mhs, jadwal=jadwal, semester="Ganjil 2026")
PengajuanPerubahan.objects.get_or_create(jadwal=jadwal, dosen=dosen,
                                         defaults={"alasan": "Contoh pengajuan pindah jam"})
print("Data contoh berhasil dibuat.")
