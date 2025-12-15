# warga/views.py

from rest_framework import viewsets, permissions, status
from rest_framework.permissions import IsAuthenticatedOrReadOnly
# IMPOR FILTER BACKENDS
from rest_framework.filters import SearchFilter, OrderingFilter 
# IMPOR django_filters
from django_filters.rest_framework import DjangoFilterBackend
# PERBAIKAN: Import yang hilang untuk PengaduanFilter
import django_filters 

from .serializers import WargaSerializer, PengaduanSerializer
from .models import Warga, Pengaduan

# --- Filter Kustom untuk Model Pengaduan ---
# Ini diperlukan agar bisa memfilter berdasarkan field relasi (warga)
class PengaduanFilter(django_filters.FilterSet):
    class Meta:
        model = Pengaduan
        fields = {
            # Memungkinkan filtering eksak berdasarkan status (e.g., ?status=BARU)
            'status': ['exact'], 
            # Memungkinkan filtering berdasarkan ID warga (e.g., ?warga=1)
            'warga': ['exact'], 
        }

# --- WargaViewSet ---
class WargaViewSet(viewsets.ModelViewSet):
    queryset = Warga.objects.all().order_by('-tanggal_registrasi') 
    serializer_class = WargaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    # --- FITUR ESENSIAL ---
    filter_backends = [SearchFilter, OrderingFilter]
    
    # Field yang bisa dicari (?search=)
    search_fields = ['nama_lengkap', 'nik', 'alamat'] 
    
    # Field yang bisa diurutkan (?ordering=)
    ordering_fields = ['nama_lengkap', 'tanggal_registrasi']

# --- PengaduanViewSet (Final) ---
class PengaduanViewSet(viewsets.ModelViewSet):
    # Urutkan berdasarkan tanggal lapor terbaru
    queryset = Pengaduan.objects.all().order_by('-tanggal_lapor') 
    serializer_class = PengaduanSerializer
    
    # Hak Akses: Baca oleh siapapun, Edit/Buat hanya oleh yang login
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    # --- FITUR ESENSIAL (Searching, Ordering, Filtering Kustom) ---
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    
    # AKTIFKAN PENGGUNAAN FILTER KUSTOM (Perbaikan #1)
    filterset_class = PengaduanFilter 
    # Hapus baris 'filter_fields' karena sudah dihandle oleh filterset_class.
    
    # Field yang bisa dicari (?search=)
    search_fields = ['judul', 'deskripsi', 'status', 'warga__nama_lengkap'] 
    
    # Field yang bisa diurutkan (?ordering=)
    ordering_fields = ['status', 'tanggal_lapor', 'warga__nama_lengkap']
    
    # --- LOGIKA KUSTOM: Mengisi Petugas Penanganan dan Waktu ---
    
    # Digunakan saat membuat objek (POST)
    def perform_create(self, serializer):
        # Asumsi: Pengaduan baru selalu dibuat dengan status 'BARU'.
        serializer.save(status='BARU')

    # Digunakan saat mengubah objek (PUT/PATCH)
    def perform_update(self, serializer):
        # Ambil objek Pengaduan sebelum perubahan
        instance = self.get_object()
        
        # Simpan objek yang baru diserialisasi
        updated_instance = serializer.save()

        # Cek apakah status diubah
        if instance.status != updated_instance.status:
            # Jika status berubah dan user sedang login:
            if self.request.user.is_authenticated:
                # Otomatis mengisi petugas penanganan dengan user yang sedang login
                updated_instance.petugas_penanganan = self.request.user
                
                # Cukup simpan (save) saja. 
                # Model akan otomatis meng-update tanggal_update karena auto_now=True.
                updated_instance.save() 
                
                # Jika Anda ingin lebih eksplisit, Anda bisa kembali menggunakan:
                # updated_instance.save(update_fields=['petugas_penanganan', 'tanggal_update'])