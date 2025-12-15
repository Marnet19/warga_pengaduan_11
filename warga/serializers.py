# warga/serializers.py

from rest_framework import serializers
from .models import Warga, Pengaduan

class WargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warga
        fields = '__all__'

# --- Serializer untuk Model Pengaduan yang Telah Diperluas ---

class PengaduanSerializer(serializers.ModelSerializer):
    # 1. Menampilkan nama lengkap Warga yang melapor (Read Only)
    warga_nama = serializers.ReadOnlyField(source='warga.nama_lengkap') 
    
    # 2. Menampilkan username Petugas yang menangani (Read Only)
    # Gunakan pelapor.username jika Anda menggunakan field 'pelapor' seperti contoh sebelumnya.
    # Karena model terbaru menggunakan 'petugas_penanganan', kita pakai:
    petugas_username = serializers.ReadOnlyField(source='petugas_penanganan.username') 
    
    # 3. Menampilkan status label, bukan hanya kode ('BARU', 'DIPROSES', dll.)
    # get_status_display() adalah metode bawaan Django untuk ChoiceField
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Pengaduan
        fields = [
            'id', 
            'judul', 
            'deskripsi', 
            'status', 
            'status_display', # Field baru untuk tampilan label
            'warga',          # ID Warga (input saat membuat/update)
            'warga_nama',     # Nama Warga (output)
            'petugas_penanganan', # ID Petugas (input/output)
            'petugas_username',   # Username Petugas (output)
            'tanggal_lapor', 
            'tanggal_update', # Field baru dari model
        ]
        
        read_only_fields = (
            'tanggal_lapor', 
            'tanggal_update', 
            'warga_nama', 
            'status_display',
            'petugas_username',
        )

# Catatan Penting: 
# Field 'warga' (ForeignKey ke Warga) tidak dimasukkan ke read_only_fields 
# karena user/admin API perlu memasukkan ID Warga saat membuat pengaduan baru.