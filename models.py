from django.db import models


class User(models.Model):
    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(max_length=10, choices=[(r, r) for r in ("admin", "dosen", "mahasiswa")])

    class Meta:
        db_table = "USER"


class Dosen(models.Model):
    user = models.OneToOneField(User, on_delete=models.PROTECT)
    nidn = models.CharField(max_length=20, unique=True)
    nama = models.CharField(max_length=100)

    class Meta:
        db_table = "DOSEN"


class Mahasiswa(models.Model):
    user = models.OneToOneField(User, on_delete=models.PROTECT)
    nim = models.CharField(max_length=20, unique=True)
    nama = models.CharField(max_length=100)

    class Meta:
        db_table = "MAHASISWA"


class MataKuliah(models.Model):
    kode = models.CharField(max_length=10, unique=True)
    nama = models.CharField(max_length=100)
    sks = models.PositiveSmallIntegerField()

    class Meta:
        db_table = "MATA_KULIAH"


class Ruangan(models.Model):
    nama = models.CharField(max_length=50, unique=True)
    kapasitas = models.PositiveIntegerField()

    class Meta:
        db_table = "RUANGAN"


class Jadwal(models.Model):
    dosen = models.ForeignKey(Dosen, on_delete=models.PROTECT)
    mata_kuliah = models.ForeignKey(MataKuliah, on_delete=models.PROTECT)
    ruangan = models.ForeignKey(Ruangan, on_delete=models.PROTECT)
    hari = models.CharField(max_length=10)
    jam_mulai = models.TimeField()
    jam_selesai = models.TimeField()

    class Meta:
        db_table = "JADWAL"


class Krs(models.Model):
    mahasiswa = models.ForeignKey(Mahasiswa, on_delete=models.PROTECT)
    jadwal = models.ForeignKey(Jadwal, on_delete=models.PROTECT)
    semester = models.CharField(max_length=20)

    class Meta:
        db_table = "KRS"
        constraints = [models.UniqueConstraint(fields=["mahasiswa", "jadwal", "semester"], name="krs_unik")]


class PengajuanPerubahan(models.Model):
    jadwal = models.ForeignKey(Jadwal, on_delete=models.PROTECT)
    dosen = models.ForeignKey(Dosen, on_delete=models.PROTECT)
    alasan = models.TextField()
    status = models.CharField(max_length=10, default="menunggu",
                              choices=[(s, s) for s in ("menunggu", "disetujui", "ditolak")])

    class Meta:
        db_table = "PENGAJUAN_PERUBAHAN"
