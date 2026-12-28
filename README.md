# REST API Jadwal Kuliah (Django)

## Jalankan di laptop (VS Code, buka folder ini, lalu Terminal)
    python -m venv venv
    venv\Scripts\activate          (Linux/Mac: source venv/bin/activate)
    pip install -r requirements.txt
    python manage.py migrate
    python isi_contoh.py
    python manage.py runserver

Buka http://127.0.0.1:8000/api/

## Deploy ke PythonAnywhere
1. Upload elearning_api.zip di tab Files, lalu buka Bash console:

       unzip elearning_api.zip
       cd elearning_api
       mkvirtualenv --python=/usr/bin/python3.13 venv
       pip install -r requirements.txt
       python manage.py migrate
       python isi_contoh.py

2. Tab Web > Add a new web app > Manual configuration > Python 3.13
3. Isi Virtualenv: /home/USERNAME/.virtualenvs/venv
4. Ganti seluruh isi file WSGI (ganti USERNAME):

       import sys
       sys.path.insert(0, '/home/USERNAME/elearning_api')
       from config.wsgi import application

5. Klik Reload, buka https://USERNAME.pythonanywhere.com/api/

## Akun
| Username | Password  | Role      |
|----------|-----------|-----------|
| admin    | Admin123! | admin     |
| dosen1   | Dosen123! | dosen     |
| mhs1     | Mhs123!   | mahasiswa |

## Method
GET bebas. POST / PUT / PATCH / DELETE wajib login akun admin (Basic Auth).

    curl -u admin:Admin123! -X POST http://127.0.0.1:8000/api/ruangan/ -d "{\"nama\":\"Ruang 2\",\"kapasitas\":40}"

Rancangan database dan API: lihat RANCANGAN.md dan erd.png.
