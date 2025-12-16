from rest_framework import serializers
from .models import Warga, Pengaduan

class WargaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warga
        fields = '__all__'

class PengaduanSerializer(serializers.ModelSerializer):
    # Menampilkan nama warga (optional, agar JSON lebih informatif)
    nama_pelapor = serializers.ReadOnlyField(source='warga.nama')

    class Meta:
        model = Pengaduan
        fields = '__all__'