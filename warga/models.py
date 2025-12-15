from django.db import models
from django.contrib.auth.models import User # Import model User bawaan Django

class Warga(models.Model):
    nik = models.CharField(max_length=16, unique=True)
    nama_lengkap = models.CharField(max_length=100)
    alamat = models.TextField()
    tanggal_registrasi = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nama_lengkap

# --- PERBAIKAN DAN PENAMBAHAN MODEL PENGADUAN ---

class Pengaduan(models.Model):
    STATUS_CHOICES = [
        ('BARU', 'Baru Dibuat'),
        ('DIPROSES', 'Sedang Diproses'),
        ('SELESAI', 'Selesai Dikerjakan'),
        ('DITOLAK', 'Ditolak/Tidak Valid'), # Tambahan status opsional
    ]

    judul = models.CharField(max_length=150)
    deskripsi = models.TextField()
    
    # Relasi wajib ke Warga yang membuat pengaduan
    warga = models.ForeignKey(
        Warga, 
        on_delete=models.CASCADE, 
        related_name='daftar_pengaduan' # Nama relasi balik
    )
    
    # Tambahan: Relasi ke User (Operator) yang menangani pengaduan
    petugas_penanganan = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='pengaduan_yang_ditangani',
        verbose_name='Petugas Penanganan'
    )
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='BARU')
    
    # Tambahan: Field untuk pelacakan waktu
    tanggal_lapor = models.DateTimeField(auto_now_add=True)
    tanggal_update = models.DateTimeField(auto_now=True) # Otomatis update setiap perubahan
    
    def __str__(self):
        return f"{self.judul} ({self.status})"
    
    class Meta:
        # Menentukan urutan default (pengaduan terbaru muncul paling atas)
        ordering = ['-tanggal_lapor'] 
        verbose_name_plural = 'Daftar Pengaduan' # Nama yang lebih baik di Admin