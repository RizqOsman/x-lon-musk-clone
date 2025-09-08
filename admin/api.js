// File API untuk menangani operasi CRUD terhadap users.json
// Fungsi untuk membaca data pengguna
async function getUsers() {
    try {
        const response = await fetch('users.json');
        if (!response.ok) {
            throw new Error('Gagal memuat data pengguna');
        }
        return await response.json();
    } catch (error) {
        console.error('Error:', error);
        return [];
    }
}

// Fungsi untuk menambahkan pengguna baru
async function addUser(userData) {
    try {
        // Dalam implementasi browser-only, kita hanya bisa menampilkan pesan
        // bahwa fitur ini memerlukan server backend
        alert('Fitur penambahan pengguna memerlukan server backend.\n' +
              'Silakan jalankan API server terpisah dengan perintah:\n' +
              'cd admin && python api.py');
        return { success: false, message: 'Fitur memerlukan server backend' };
    } catch (error) {
        console.error('Error:', error);
        return { success: false, message: error.message };
    }
}

// Fungsi untuk menghapus pengguna
async function deleteUser(userId) {
    try {
        // Dalam implementasi browser-only, kita hanya bisa menampilkan pesan
        // bahwa fitur ini memerlukan server backend
        alert('Fitur penghapusan pengguna memerlukan server backend.\n' +
              'Silakan jalankan API server terpisah dengan perintah:\n' +
              'cd admin && python api.py');
        return { success: false, message: 'Fitur memerlukan server backend' };
    } catch (error) {
        console.error('Error:', error);
        return { success: false, message: error.message };
    }
}

// Mengekspor fungsi-fungsi agar bisa digunakan di halaman admin
window.UserAPI = {
    getUsers,
    addUser,
    deleteUser
};