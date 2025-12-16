# warga/models.py

from django.db import models
from django.contrib.auth.models import User # Import model User bawaan Django

class Warga(models.Model):
    nik = models.CharField(max_length=16, unique=True)
    
    # PERBAIKAN: Tambahkan null=True dan blank=True
    # Ini membuat field opsional (tidak wajib diisi) dan mengatasi error 400 jika kosong
    nama_lengkap = models.CharField(max_length=100, null=True, blank=True)
    alamat = models.TextField(null=True, blank=True)
    
    # PENAMBAHAN FIELD: no_telepon (Juga dibuat opsional)
    no_telepon = models.CharField(max_length=15, null=True, blank=True)
    
    tanggal_registrasi = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nama_lengkap

# --- PERBAIKAN DAN PENAMBAHAN MODEL PENGADUAN ---

class Pengaduan(models.Model):
    STATUS_CHOICES = [
        ('BARU', 'Baru Dibuat'),
        ('DIPROSES', 'Sedang Diproses'),
        ('SELESAI', 'Selesai Dikerjakan'),
        ('DITOLAK', 'Ditolak/Tidak Valid'), 
    ]

    judul = models.CharField(max_length=150)
    deskripsi = models.TextField()
    
    # Relasi wajib ke Warga yang membuat pengaduan
    warga = models.ForeignKey(
        Warga, 
        on_delete=models.CASCADE, 
        related_name='daftar_pengaduan' 
    )
    
    # Relasi ke User (Operator) yang menangani pengaduan
    petugas_penanganan = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='pengaduan_yang_ditangani',
        verbose_name='Petugas Penanganan'
    )
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='BARU')
    
    # Field untuk pelacakan waktu
    tanggal_lapor = models.DateTimeField(auto_now_add=True)
    tanggal_update = models.DateTimeField(auto_now=True) # Otomatis update setiap perubahan
    
    def __str__(self):
        return f"{self.judul} ({self.status})"
    
    class Meta:
        ordering = ['-tanggal_lapor'] 
        verbose_name_plural = 'Daftar Pengaduan'