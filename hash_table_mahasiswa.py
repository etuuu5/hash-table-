class Mahasiswa:
    def __init__(self, nim, nama, prodi, semester):
        """
        Konstruktor untuk menyimpan atribut data mahasiswa.

        Parameter:
        - nim      : Nomor Induk Mahasiswa 
        - nama     : Nama lengkap mahasiswa 
        - prodi    : Program studi mahasiswa
        - semester : Semester aktif mahasiswa 
        """
        self.nim      = nim
        self.nama     = nama
        self.prodi    = prodi
        self.semester = semester

    def __str__(self):
        """Representasi string dari objek Mahasiswa."""
        return (
            f"  NIM      : {self.nim}\n"
            f"  Nama     : {self.nama}\n"
            f"  Prodi    : {self.prodi}\n"
            f"  Semester : {self.semester}"
        )
# CLASS HASH TABLE
# Implementasi Hash Table dengan metode Linear Probing
class HashTable:
    def __init__(self, table_size=10):
        """
        Konstruktor Hash Table.

        Parameter:
        - table_size : Ukuran tabel hash (default = 10)

        Struktur:
        - self.table : List berukuran table_size, diisi None (kosong)
        """
        self.table_size = table_size
        self.table      = [None] * self.table_size  # Inisialisasi semua slot kosong
    # FUNGSI HASH
    # Menghitung index awal berdasarkan NIM
    def hash_function(self, nim):
        """
        Fungsi hash sederhana menggunakan operasi modulo.

        Rumus: hash_index = NIM % table_size

        Parameter:
        - nim : Nomor Induk Mahasiswa (integer)

        Return:
        - index : Posisi awal dalam tabel hash (integer)
        """
        return nim % self.table_size
    # FUNGSI INSERT (TAMBAH DATA)
    # Menyimpan data mahasiswa ke dalam hash table
    # dengan penanganan collision via Linear Probing
    def insert(self, mahasiswa, verbose=True):
        """
        Menyimpan objek Mahasiswa ke dalam hash table.

        Algoritma:
        1. Hitung hash_index = NIM % table_size
        2. Jika slot kosong  → simpan data di sana
        3. Jika slot terisi  → terjadi COLLISION
           Gunakan Linear Probing: index = (hash_index + i) % table_size
           Ulangi hingga slot kosong ditemukan

        Parameter:
        - mahasiswa : Objek Mahasiswa yang akan disimpan
        - verbose   : Jika True, tampilkan proses detail (default=True)
        """
        nim         = mahasiswa.nim
        hash_index  = self.hash_function(nim)   

        if verbose:
            print(f"\n  [INSERT] NIM {nim}")
            print(f"  Hash Index Awal  : {nim} % {self.table_size} = {hash_index}")

        # Linear Probing: coba setiap slot mulai dari hash_index
        for i in range(self.table_size):
            # Rumus Linear Probing
            probe_index = (hash_index + i) % self.table_size

            if verbose:
                if i == 0:
                    # Percobaan pertama (tanpa probing)
                    print(f"  Cek Index        : {probe_index}", end="")
                else:
                    # Probing ke slot berikutnya
                    print(f"  *** COLLISION pada index {probe_index - 1 if probe_index > 0 else self.table_size - 1} ***")
                    print(f"  Linear Probing   : ({hash_index} + {i}) % {self.table_size} = {probe_index}")
                    print(f"  Cek Index        : {probe_index}", end="")

            if self.table[probe_index] is None:
                # Slot kosong ditemukan → simpan data
                self.table[probe_index] = mahasiswa
                if verbose:
                    print(f" → Kosong ✓")
                    print(f"  Data berhasil disimpan pada index {probe_index}")
                return
            else:
                # Slot sudah terisi → lanjut probing
                if verbose:
                    print(f" → Terisi oleh NIM {self.table[probe_index].nim}")

        # Jika semua slot penuh
        if verbose:
            print("\n  [ERROR] Hash Table penuh! Data tidak dapat disimpan.")
        else:
            print(f"  [ERROR] NIM {mahasiswa.nim} gagal - Hash Table penuh!")
    # FUNGSI SEARCH (CARI DATA)
    # Mencari data mahasiswa berdasarkan NIM
    def search(self, nim):
        """
        Mencari data mahasiswa berdasarkan NIM.

        Algoritma:
        1. Hitung hash_index = NIM % table_size
        2. Cek slot di hash_index
           - Jika cocok          → data ditemukan
           - Jika kosong         → data tidak ada
           - Jika NIM berbeda    → terjadi collision saat insert,
             lanjut Linear Probing

        Parameter:
        - nim : NIM mahasiswa yang dicari (integer)

        Return:
        - (mahasiswa, index) jika ditemukan
        - None jika tidak ditemukan
        """
        hash_index = self.hash_function(nim)   

        print(f"\n  [SEARCH] NIM {nim}")
        print(f"  Hash Index Awal  : {nim} % {self.table_size} = {hash_index}")

        for i in range(self.table_size):
            probe_index = (hash_index + i) % self.table_size

            if i == 0:
                print(f"  Cek Index        : {probe_index}", end="")
            else:
                print(f"  Linear Probing   : ({hash_index} + {i}) % {self.table_size} = {probe_index}")
                print(f"  Cek Index        : {probe_index}", end="")

            if self.table[probe_index] is None:
                # Slot kosong → data pasti tidak ada
                print(f" → Kosong (pencarian berhenti)")
                return None
            elif self.table[probe_index].nim == nim:
                # Data ditemukan
                print(f" → Ditemukan! ✓")
                return (self.table[probe_index], probe_index)
            else:
                # Slot terisi NIM lain → lanjut probing
                print(f" → Terisi NIM {self.table[probe_index].nim} (bukan target)")

        return None    
    # FUNGSI DISPLAY (TAMPILKAN ISI HASH TABLE)
    def display(self):
        """
        Menampilkan seluruh isi hash table secara visual.
        Menunjukkan setiap index beserta data yang tersimpan,
        atau 'Kosong' jika slot belum terisi.
        """
        print("\n" + "=" * 50)
        print("         ISI HASH TABLE")
        print("=" * 50)
        print(f"  {'Index':<8} {'Status'}")
        print("  " + "-" * 44)

        for i in range(self.table_size):
            if self.table[i] is None:
                print(f"  Index {i:<4} : Kosong")
            else:
                mhs = self.table[i]
                print(f"  Index {i:<4} : {mhs.nim} - {mhs.nama} ({mhs.prodi}, Sem {mhs.semester})")

        print("=" * 50)

# FUNGSI-FUNGSI MENU
# Menangani interaksi dengan pengguna di console

def menu_tambah(hash_table):
    """Menangani input dan penyimpanan data mahasiswa baru."""
    print("\n" + "=" * 50)
    print("       TAMBAH DATA MAHASISWA")
    print("=" * 50)

    try:
        nim      = int(input("  Masukkan NIM      : "))
        nama     = input("  Masukkan Nama     : ").strip()
        prodi    = input("  Masukkan Prodi    : ").strip()
        semester = int(input("  Masukkan Semester : "))
    except ValueError:
        print("\n  [ERROR] NIM dan Semester harus berupa angka!")
        return

    if not nama or not prodi:
        print("\n  [ERROR] Nama dan Prodi tidak boleh kosong!")
        return

    mahasiswa = Mahasiswa(nim, nama, prodi, semester)

    print("\n  --- Proses Penyimpanan ---")
    hash_table.insert(mahasiswa)


def menu_cari(hash_table):
    """Menangani pencarian data mahasiswa berdasarkan NIM."""
    print("\n" + "=" * 50)
    print("       CARI DATA MAHASISWA")
    print("=" * 50)

    try:
        nim = int(input("  Masukkan NIM yang dicari : "))
    except ValueError:
        print("\n  [ERROR] NIM harus berupa angka!")
        return

    print("\n  --- Proses Pencarian ---")
    hasil = hash_table.search(nim)

    print()
    if hasil:
        mhs, index = hasil
        print("  ✓ DATA DITEMUKAN")
        print("  " + "-" * 30)
        print(mhs)
        print(f"  Index Penyimpanan : {index}")
    else:
        print("  ✗ DATA TIDAK DITEMUKAN")
        print(f"  NIM {nim} tidak ada dalam hash table.")


def menu_tampilkan_semua(hash_table):
    """
    Menampilkan seluruh data mahasiswa yang tersimpan
    dalam hash table secara terurut berdasarkan index.
    Hanya menampilkan slot yang terisi (tidak kosong).
    """
    LEBAR = 87
    print("\n" + "=" * LEBAR)
    print("                   DAFTAR SELURUH MAHASISWA")
    print("=" * LEBAR)

    mahasiswa_list = [
        (i, slot) for i, slot in enumerate(hash_table.table)
        if slot is not None
    ]

    if not mahasiswa_list:
        print("  (Belum ada data mahasiswa yang tersimpan.)")
        print("=" * LEBAR)
        return

    print(f"  Total Mahasiswa  : {len(mahasiswa_list)} dari {hash_table.table_size} slot")
    print("  " + "-" * (LEBAR - 2))
    print(f"  {'No.':<4}  {'Index':<6}  {'NIM':<9}  {'Nama':<30}  {'Prodi':<18}  Semester")
    print("  " + "-" * (LEBAR - 2))

    for no, (index, mhs) in enumerate(mahasiswa_list, start=1):
        print(f"  {no:<4}  {index:<6}  {mhs.nim:<9}  {mhs.nama:<30}  {mhs.prodi:<18}  {mhs.semester}")

    print("=" * LEBAR)

# DATA DEMO 33 MAHASISWA

def get_data_demo():
    """
    Mengembalikan list 33 objek Mahasiswa dengan data dummy.
    NIM format: 2301XXX (angkatan 2023, kelas 01)
    Prodi: rotasi antara Informatika, Sistem Informasi, Teknik Komputer
    """
    data = [
        Mahasiswa(2301001, "Ariansyah Pradhana",          "Informatika",        3),
        Mahasiswa(2301002, "Samsul Hidayat",              "Sistem Informasi",   3),
        Mahasiswa(2301003, "Giras Danu Pratama",          "Teknik Komputer",    3),
        Mahasiswa(2301004, "Muhammad Abrar Pambudi",      "Informatika",        3),
        Mahasiswa(2301005, "Syahira Audynaia Suprapto",   "Sistem Informasi",   3),
        Mahasiswa(2301006, "Habib Musyafa",               "Teknik Komputer",    3),
        Mahasiswa(2301007, "Rafli Ali Rabani",            "Informatika",        3),
        Mahasiswa(2301008, "Bagas Adi Kurniawan",         "Sistem Informasi",   3),
        Mahasiswa(2301009, "David Tegar Satrio",          "Teknik Komputer",    3),
        Mahasiswa(2301010, "Dita Rajbhilla",              "Informatika",        3),
        Mahasiswa(2301011, "Vina Rahma Aulia",            "Sistem Informasi",   3),
        Mahasiswa(2301012, "Juanda",                      "Teknik Komputer",    3),
        Mahasiswa(2301013, "Bagja Sugihar",               "Informatika",        3),
        Mahasiswa(2301014, "Raffi Ibtihal Hanuki",        "Sistem Informasi",   3),
        Mahasiswa(2301015, "Firman Abadi Laia",           "Teknik Komputer",    3),
        Mahasiswa(2301016, "Achmad Romdoni",              "Informatika",        3),
        Mahasiswa(2301017, "Ibnu Rijal Tafsiri",          "Sistem Informasi",   3),
        Mahasiswa(2301018, "Moehamad Azrie Adziqri",      "Teknik Komputer",    3),
        Mahasiswa(2301019, "Alvin Suryadi Praja",         "Informatika",        3),
        Mahasiswa(2301020, "Muhammad Sidiq",              "Sistem Informasi",   3),
        Mahasiswa(2301021, "Deva Awwalul Badriyah",       "Teknik Komputer",    3),
        Mahasiswa(2301022, "Vikry Surya Pangestu",        "Informatika",        3),
        Mahasiswa(2301023, "Maulana Aditya Pratama Putra","Sistem Informasi",   3),
        Mahasiswa(2301024, "Chaerul Ihsan",               "Teknik Komputer",    3),
        Mahasiswa(2301025, "Epa Yulianti",                "Informatika",        3),
        Mahasiswa(2301026, "Heka Nopbigantara",           "Sistem Informasi",   3),
        Mahasiswa(2301027, "Jizcri Ummul Wildan Hakim",   "Teknik Komputer",    3),
        Mahasiswa(2301028, "Jaya Yusuf",                  "Informatika",        3),
        Mahasiswa(2301029, "Razif Syihabuddin",           "Sistem Informasi",   3),
        Mahasiswa(2301030, "Khalid Al Fikri",             "Teknik Komputer",    3),
        Mahasiswa(2301031, "Arya Naufal Dzaky Taqwim",    "Informatika",        3),
        Mahasiswa(2301032, "Pujo Pangestu",               "Sistem Informasi",   3),
        Mahasiswa(2301033, "Triandina Aulia Putri",       "Teknik Komputer",    3),
    ]
    return data


def muat_data_demo():
    """
    Membuat HashTable baru (ukuran 41) dan memuat
    seluruh 33 data mahasiswa demo secara diam-diam (tanpa verbose).
    Mengembalikan HashTable yang sudah terisi.
    """
    print("\n" + "=" * 60)
    print("     MEMUAT DATA 33 MAHASISWA DEMO")
    print("=" * 60)
    print("  Membuat HashTable baru dengan ukuran 41...")
    print("  (Ukuran 41 dipilih agar load factor ~80%, distribusi baik)")
    print("  Fungsi Hash : NIM % 41")
    print("=" * 60)

    ht   = HashTable(table_size=41)
    data = get_data_demo()

    for mhs in data:
        ht.insert(mhs, verbose=False)   # Insert tanpa output verbose

    print(f"\n  ✓ {len(data)} data mahasiswa berhasil dimuat!")
    print(f"  Slot terpakai : {len(data)} / {ht.table_size}")
    print(f"  Load Factor   : {len(data)/ht.table_size*100:.1f}%")
    print("=" * 60)
    print("  Gunakan menu 4 untuk melihat daftar mahasiswa.")
    print("=" * 60)

    return ht


def demo_collision(hash_table):
    """
    Demonstrasi otomatis collision menggunakan data asli dari 33 mahasiswa.

    Algoritma:
    1. Ambil seluruh 33 data mahasiswa dari get_data_demo()
    2. Kelompokkan berdasarkan hash index (NIM % table_size)
    3. Pilih kelompok dengan jumlah collision terbanyak
    4. Insert kelompok tersebut ke hash_table dengan verbose=True
       agar proses Linear Probing terlihat jelas
    """

    data_all = get_data_demo()

    kelompok = {}
    for mhs in data_all:
        idx = mhs.nim % hash_table.table_size
        if idx not in kelompok:
            kelompok[idx] = []
        kelompok[idx].append(mhs)

    hash_index_demo = max(kelompok, key=lambda k: len(kelompok[k]))
    data_collision  = kelompok[hash_index_demo]

    nim_list = ", ".join(str(m.nim) for m in data_collision)

    print("\n" + "=" * 50)
    print("    DEMONSTRASI COLLISION & LINEAR PROBING")
    print("=" * 50)
    print(f"  Menggunakan data ASLI dari 33 mahasiswa")
    print(f"  Table Size        : {hash_table.table_size}")
    print(f"  Hash Index Sama   : {hash_index_demo}")
    print(f"  Jumlah Collision  : {len(data_collision)} mahasiswa")
    print(f"  NIM               : {nim_list}")
    print(f"  Rumus             : NIM % {hash_table.table_size} = {hash_index_demo} (semua)")
    print("=" * 50)

    for mhs in data_collision:
        print(f"\n{'─' * 50}")
        hash_table.insert(mhs)

    print(f"\n{'─' * 50}")
    print("\n  Seluruh data collision berhasil dimasukkan.")
    hash_table.display()

# FUNGSI UTAMA (MAIN)
# Menjalankan loop menu utama program

def main():
    """
    Fungsi utama yang menjalankan program console.
    Menampilkan menu dan mengarahkan ke fungsi yang sesuai.
    """

    hash_table = HashTable(table_size=41)
    for mhs in get_data_demo():
        hash_table.insert(mhs, verbose=False)

    print()
    print("=" * 50)
    print("  SISTEM PENCARIAN DATA MAHASISWA")
    print("  Hash Table + Linear Probing")
    print("=" * 50)
    print(f"  Ukuran Hash Table : {hash_table.table_size}")
    print(f"  Fungsi Hash       : NIM % {hash_table.table_size}")
    print(f"  Data Termuat      : 33 mahasiswa")
    print("=" * 50)

    while True:
        print("\n" + "=" * 50)
        print("              MENU UTAMA")
        print("=" * 50)
        print("  1. Tambah Data Mahasiswa")
        print("  2. Cari Data Mahasiswa")
        print("  3. Tampilkan Hash Table")
        print("  4. Tampilkan Seluruh Mahasiswa")
        print("  5. Demonstrasi Collision")
        print("  6. Keluar")
        print("=" * 50)

        pilihan = input("  Pilih menu [1-6] : ").strip()

        if pilihan == "1":
            menu_tambah(hash_table)

        elif pilihan == "2":
            menu_cari(hash_table)

        elif pilihan == "3":
            hash_table.display()

        elif pilihan == "4":
            menu_tampilkan_semua(hash_table)

        elif pilihan == "5":
            # Buat instance HashTable baru agar demo bersih
            demo_ht = HashTable(table_size=10)
            demo_collision(demo_ht)

        elif pilihan == "6":
            print("\n  Program selesai. Terima kasih!\n")
            break

        else:
            print("\n  [!] Pilihan tidak valid. Masukkan angka 1-6.")

if __name__ == "__main__":
    main()
