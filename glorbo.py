# Kelas Buku untuk menyimpan data buku
class Buku:
    def __init__(self, id_buku, judul, penulis, tahun_terbit):
        self.id_buku = id_buku
        self.judul = judul
        self.penulis = penulis
        self.tahun_terbit = tahun_terbit

    def __str__(self):
        return f"ID: {self.id_buku}, Judul: {self.judul}, Penulis: {self.penulis}, Tahun Terbit: {self.tahun_terbit}"

# Kelas Peminjaman untuk menyimpan data peminjaman buku
class Peminjaman:
    def __init__(self, id_buku, nama_peminjam, tanggal_peminjaman):
        self.id_buku = id_buku
        self.nama_peminjam = nama_peminjam
        self.tanggal_peminjaman = tanggal_peminjaman

    def __str__(self):
        return f"Buku ID: {self.id_buku}, Peminjam: {self.nama_peminjam}, Tanggal Peminjaman: {self.tanggal_peminjaman}"

# Daftar buku yang berisi objek Buku
list_buku = [
    Buku(1, "Python Dasar", "riki", 2020),
    Buku(2, "Pemrograman Web", "kevin", 2021),
    Buku(3, "Data Science dengan Python", "amba", 2022)
]

# Daftar peminjaman yang berisi objek Peminjaman
list_peminjaman = []

# Fungsi untuk menambah buku baru
def tambah_buku(id_buku, judul, penulis, tahun_terbit):
    buku_baru = Buku(id_buku, judul, penulis, tahun_terbit)
    list_buku.append(buku_baru)

# Fungsi untuk menghapus buku berdasarkan ID
def hapus_buku(id_buku):
    global list_buku
    list_buku = [buku for buku in list_buku if buku.id_buku != id_buku]

# Fungsi untuk mengupdate informasi buku
def update_buku(id_buku, judul=None, penulis=None, tahun_terbit=None):
    for buku in list_buku:
        if buku.id_buku == id_buku:
            if judul:
                buku.judul = judul
            if penulis:
                buku.penulis = penulis
            if tahun_terbit:
                buku.tahun_terbit = tahun_terbit
            break

# Fungsi untuk melakukan peminjaman buku
def pinjam_buku(id_buku, nama_peminjam, tanggal_peminjaman):
    peminjaman_baru = Peminjaman(id_buku, nama_peminjam, tanggal_peminjaman)
    list_peminjaman.append(peminjaman_baru)

# Fungsi untuk melihat daftar buku
def lihat_buku():
    for buku in list_buku:
        print(buku)

# Fungsi untuk melihat daftar peminjaman
def lihat_peminjaman():
    for peminjaman in list_peminjaman:
        print(peminjaman)

# Contoh Penggunaan CRUD
print("Daftar Buku Sebelum Modifikasi:")
lihat_buku()

# Menambahkan buku baru
tambah_buku(4, "Artificial Intelligence", "Robert Langdon", 2023)
print("\nDaftar Buku Setelah Menambah Buku Baru:")
lihat_buku()

# Mengupdate buku
update_buku(2, penulis="Rudy Hartono")
print("\nDaftar Buku Setelah Update Penulis Buku ID 2:")
lihat_buku()

# Menghapus buku
hapus_buku(1)
print("\nDaftar Buku Setelah Menghapus Buku ID 1:")
lihat_buku()

# Peminjaman Buku
pinjam_buku(2, "Andi", "2025-08-21")
print("\nDaftar Peminjaman Buku:")
lihat_peminjaman()
