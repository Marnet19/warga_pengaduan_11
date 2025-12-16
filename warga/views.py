# warga/views.py

from rest_framework import viewsets, permissions, status
# Hapus import IsAuthenticatedOrReadOnly yang lama.
# Gunakan AllowAny, yang mengizinkan GET dan POST anonim.
from rest_framework.permissions import AllowAny 
# IMPOR FILTER BACKENDS
from rest_framework.filters import SearchFilter, OrderingFilter 
# IMPOR django_filters
from django_filters.rest_framework import DjangoFilterBackend
# PERBAIKAN: Import yang hilang untuk PengaduanFilter
import django_filters 

from .serializers import WargaSerializer, PengaduanSerializer
from .models import Warga, Pengaduan

# --- Filter Kustom untuk Model Pengaduan ---
class PengaduanFilter(django_filters.FilterSet):
    class Meta:
        model = Pengaduan
        fields = {
            'status': ['exact'], 
            'warga': ['exact'], 
        }

# --- WargaViewSet ---
class WargaViewSet(viewsets.ModelViewSet):
    queryset = Warga.objects.all().order_by('-tanggal_registrasi') 
    serializer_class = WargaSerializer
    
    # KOREKSI UTAMA: Mengizinkan POST/GET anonim untuk Frontend
    permission_classes = [AllowAny] 

    # --- FITUR ESENSIAL ---
    filter_backends = [SearchFilter, OrderingFilter]
    
    search_fields = ['nama_lengkap', 'nik', 'alamat'] 
    ordering_fields = ['nama_lengkap', 'tanggal_registrasi']

# --- PengaduanViewSet (Final) ---
class PengaduanViewSet(viewsets.ModelViewSet):
    queryset = Pengaduan.objects.all().order_by('-tanggal_lapor') 
    serializer_class = PengaduanSerializer
    
    # KOREKSI UTAMA: Mengizinkan POST/GET anonim untuk Frontend
    permission_classes = [AllowAny] 
    
    # --- FITUR ESENSIAL (Searching, Ordering, Filtering Kustom) ---
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    
    filterset_class = PengaduanFilter 
    
    search_fields = ['judul', 'deskripsi', 'status', 'warga__nama_lengkap'] 
    ordering_fields = ['status', 'tanggal_lapor', 'warga__nama_lengkap']
    
    # --- LOGIKA KUSTOM: Mengisi Petugas Penanganan dan Waktu ---
    
    def perform_create(self, serializer):
        serializer.save(status='BARU')

    def perform_update(self, serializer):
        instance = self.get_object()
        updated_instance = serializer.save()

        if instance.status != updated_instance.status:
            if self.request.user.is_authenticated:
                updated_instance.petugas_penanganan = self.request.user
                updated_instance.save()