class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis
        self.dipinjam = False

    def borrow_book(self):
        if self.dipinjam:
            raise Exception("Buku sudah dipinjam!")
        else:
            self.dipinjam = True
            print("Buku berhasil dipinjam")

    def return_book(self):
        if not self.dipinjam:
            raise Exception("Buku belum dipinjam!")
        else:
            self.dipinjam = False
            print("Buku berhasil dikembalikan")


class Perpustakaan:
    def __init__(self):
        self.daftar_buku = []

    def add_book(self, buku):
        try:
            if not isinstance(buku, Buku):
                raise TypeError("Data harus berupa objek Buku")

            self.daftar_buku.append(buku)
            print("Buku berhasil ditambahkan")

        except TypeError as e:
            print("Error:", e)


# contoh penggunaan
try:
    buku1 = Buku("Python Dasar", "Andi")

    perpustakaan = Perpustakaan()
    perpustakaan.add_book(buku1)

    buku1.borrow_book()
    buku1.borrow_book()  # memicu error

except Exception as e:
    print("Terjadi error:", e)