document.addEventListener('DOMContentLoaded', () => {
    const wargaListContainer = document.getElementById('warga-list-container');
    const formPendaftaran = document.getElementById('form-pendaftaran');
    const apiUrl = 'http://127.0.0.1:8000/api/warga/';

    // 1. Fungsi Ambil Data
    window.muatData = function() {
        fetch(apiUrl)
            .then(res => res.json())
            .then(data => {
                wargaListContainer.innerHTML = '';
                const list = data.results || data;
                list.forEach(w => {
                    const div = document.createElement('div');
                    div.className = 'warga-item';
                    div.innerHTML = `<strong>${w.nama_lengkap}</strong> - NIK: ${w.nik} <br> <small>${w.alamat}</small>`;
                    wargaListContainer.appendChild(div);
                });
            })
            .catch(err => console.error("Error load data:", err));
    };

    // 2. Simpan Warga Baru
    formPendaftaran.addEventListener('submit', (e) => {
        e.preventDefault();
        const dataBaru = {
            nik: document.getElementById('nik').value,
            nama_lengkap: document.getElementById('nama_lengkap').value,
            alamat: document.getElementById('alamat').value,
            no_telepon: document.getElementById('no_telepon').value
        };

        fetch(apiUrl, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(dataBaru)
        })
        .then(res => {
            if(res.ok) {
                alert("Warga berhasil terdaftar!");
                formPendaftaran.reset();
                muatData();
            } else {
                alert("Gagal menyimpan data!");
            }
        });
    });

    muatData();
});

// 3. Logika Login (Simulasi)
function handleLogin() {
    const user = document.getElementById('username').value;
    if(user) {
        document.getElementById('login-area').style.display = 'none';
        document.getElementById('user-welcome').style.display = 'block';
        document.getElementById('user-name').innerText = user;
    } else {
        alert("Masukkan username!");
    }
}

function handleLogout() {
    document.getElementById('login-area').style.display = 'block';
    document.getElementById('user-welcome').style.display = 'none';
}

// 4. Logika Pengaduan
function togglePengaduan() {
    const sec = document.getElementById('section-pengaduan');
    sec.style.display = (sec.style.display === 'block') ? 'none' : 'block';
}

function kirimPengaduan() {
    const isi = document.getElementById('isi_pengaduan').value;
    if(isi) {
        alert("Pengaduan anda telah terkirim: " + isi);
        document.getElementById('isi_pengaduan').value = '';
        togglePengaduan();
    } else {
        alert("Isi pengaduan tidak boleh kosong!");
    }
}