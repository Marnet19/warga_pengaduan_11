# data_kelurahan/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from warga.views import WargaViewSet, PengaduanViewSet # Import ViewSet Anda

# 1. Inisialisasi DefaultRouter
router = DefaultRouter()

# 2. Daftarkan ViewSet Warga
router.register(r'warga', WargaViewSet)

# 3. Daftarkan ViewSet Pengaduan (SUDAH BENAR)
router.register(r'pengaduan', PengaduanViewSet)

# 4. Daftarkan ViewSet Pengaduan
# Catatan: Jika Anda juga menggunakan Token Authentication, Anda harus mengimpor obtain_auth_token
# dan menambahkannya di sini. Namun, untuk Browsable API, kode ini sudah cukup.
urlpatterns = [
    # URL Admin Django
    path('admin/', admin.site.urls),

    # URL Utama API (Menggunakan Router untuk Warga dan Pengaduan)
    path('api/', include(router.urls)), 
    
    # URL Login/Logout untuk Browsable API (Standard DRF)
    path('api-auth/', include('rest_framework.urls')),
]