import base64
import json

from django.contrib.auth.hashers import check_password, make_password
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.db.models import ProtectedError
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from . import models as m

TABEL = {
    "user": m.User, "dosen": m.Dosen, "mahasiswa": m.Mahasiswa,
    "mata-kuliah": m.MataKuliah, "ruangan": m.Ruangan, "jadwal": m.Jadwal,
    "krs": m.Krs, "pengajuan-perubahan": m.PengajuanPerubahan,
}


def balas(data, status=200):
    return JsonResponse(data, status=status, safe=False, json_dumps_params={"indent": 2})


def ke_dict(obj):
    # password tidak pernah ditampilkan
    return {f.attname: f.value_from_object(obj) for f in obj._meta.fields if f.name != "password"}


def beranda(request):
    return balas({"aplikasi": "REST API Jadwal Kuliah",
                  "endpoint": [request.build_absolute_uri(f"/api/{n}/") for n in TABEL]})


def simpan(request, obj, status):
    try:
        data = json.loads(request.body)
        if not isinstance(data, dict):
            raise ValueError
    except ValueError:
        return balas({"error": "Body harus berupa JSON object"}, 400)
    for f in obj._meta.fields:
        if not f.primary_key and f.attname in data:
            setattr(obj, f.attname, data[f.attname])
    try:
        obj.full_clean()
        if "password" in data:
            obj.password = make_password(str(data["password"]))
        obj.save()
    except ValidationError as e:
        return balas({"error": e.message_dict}, 400)
    except (IntegrityError, ValueError, TypeError):
        return balas({"error": "Data tidak valid atau bentrok"}, 400)
    obj.refresh_from_db()
    return balas(ke_dict(obj), status)


def ditolak(request):
    """Selain GET wajib login admin (Basic Auth)."""
    if request.method == "GET":
        return None
    try:
        jenis, isi = request.headers.get("Authorization", "").split(" ", 1)
        username, password = base64.b64decode(isi).decode().split(":", 1)
    except ValueError:
        jenis = username = password = ""
    akun = m.User.objects.filter(username=username, role="admin").first()
    if jenis.lower() != "basic" or akun is None or not check_password(password, akun.password):
        return balas({"error": "Login admin diperlukan"}, 401)


@csrf_exempt
def daftar(request, nama):
    model = TABEL.get(nama)
    if model is None:
        return balas({"error": "Endpoint tidak ada"}, 404)
    if request.method == "GET":
        return balas([ke_dict(o) for o in model.objects.order_by("pk")])
    if request.method == "POST":
        return ditolak(request) or simpan(request, model(), 201)
    return balas({"error": "Method tidak diizinkan"}, 405)


@csrf_exempt
def detail(request, nama, pk):
    model = TABEL.get(nama)
    obj = model.objects.filter(pk=pk).first() if model else None
    if obj is None:
        return balas({"error": "Data tidak ditemukan"}, 404)
    if request.method == "GET":
        return balas(ke_dict(obj))
    if request.method not in ("PUT", "PATCH", "DELETE"):
        return balas({"error": "Method tidak diizinkan"}, 405)
    if ditolak(request):
        return ditolak(request)
    if request.method == "DELETE":
        try:
            obj.delete()
        except ProtectedError:
            return balas({"error": "Data masih dipakai tabel lain"}, 409)
        return balas({"pesan": "Data dihapus"})
    return simpan(request, obj, 200)
