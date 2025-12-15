# warga/admin.py

from django.contrib import admin
from .models import Warga, Pengaduan

# Daftarkan model Anda di sini.
admin.site.register(Warga)
admin.site.register(Pengaduan)