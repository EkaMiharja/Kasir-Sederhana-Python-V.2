from datetime import datetime

# Daftar barang yang ditampung dalam dictionary
produk = {
    "1": ["Kopi Aren", 20000, "Minuman"],
    "2": ["Kopi Hitam", 25000, "Minuman"],
    "3": ["Kopi Surken", 10000, "Minuman"],
    "4": ["Yoghurt Blue", 15000, "Minuman"],
    "5": ["Jus Jambu", 15000, "Minuman"],
    "6": ["Nasi Goreng", 20000, "Makanan"],
    "7": ["Katsu Udon", 30000, "Makanan"],
    "8": ["Sushi Limo", 25000, "Makanan"],
    "9": ["Ramen Chili", 40000, "Makanan"]
}

# Keranjang
keranjang = []

def menu():
    print("================SELAMAT DATANG===============")
    print("|\t\tJapanese Restaurant Sudirman\t\t|")
    print("|\t\t\tJl. Sudirman No. 45\t\t\t\t|")
    print("=============================================")
    print("|No.|\t\t\t\t   Jenis\t\t\t\t|")
    print("=============================================")
    print("|1. |\t\t\t  Lihat Minuman\t\t\t\t|")
    print("|2. |\t\t\t  Lihat Makanan\t\t\t\t|")
    print("|3. |\t\t\t  Tambah Pesanan\t\t\t|")
    print("|4. |\t\t\t    Pembayaran\t\t\t\t|")
    print("|5. |\t\t\t\t  Keluar\t\t\t\t|")
    print("=============================================")

# Daftar minuman
def daftar_minuman():
    print("\n------------DAFTAR MINUMAN-----------")
    print("|No.| \t\tJenis\t\t| \tHarga\t|")
    for key, value in produk.items():
        if value[2] == "Minuman":
            print(f"|{key}. | {value[0]} \t\t| Rp{value[1]:,}\t|") # menyisipkan nilai dari dictionary ke dalam string
    print("-------------------------------------")
    return produk

# Daftar makanan
def daftar_makanan():
    print("-----------DAFTAR MAKANAN------------")
    print("|No.| \t\tJenis\t\t| \tHarga\t|")
    print("-------------------------------------")
    for key, value in produk.items():
        if value[2] == "Makanan":
            print(f"|{key}. | {value[0]} \t\t| Rp{value[1]:,}\t|") # menyisipkan nilai dari dictionary ke dalam string
    print("-------------------------------------")
    return produk

# Fungsi struk
def struk():
    print("\n------------------------STRUK------------------------")
    print("|\t\t\tJapanese Restaurant Sudirman\t\t\t|")
    print("|\t\t\t\t Jl. Sudirman No. 45\t\t\t\t|")
    print("|\t\t\t\t", datetime.now().strftime('%d-%m-%Y %H:%M:%S'), "\t\t\t\t|")
    print("-----------------------------------------------------")
    print("|No. | Menu\t\t\t| Harga	\t| Jumlah | Total	|")
    print("-----------------------------------------------------")
    for i, item in enumerate(keranjang, start=1): # enumerate untuk menghitung jumlah item
        print(f"|{i}.  | {item[0]} \t| Rp{item[1]:,}\t|  \t{item[2]}\t | Rp{item[3]:,}\t|")
    print("-----------------------------------------------------")
    print(f"|Total: Rp{total_sementara:,}\t\t\t\t\t\t\t\t\t|")
    print(f"|Uang yang diberikan: Rp{bayar:,}\t\t\t\t\t\t|")
    print(f"|Kembalian: Rp{kembalian:,}\t\t\t\t\t\t\t\t|")
    print("---------------------Terima kasih--------------------\n")

# Loop while utama
while True:
    menu() # Menampilkan fungsi menu
    pilihan = input("Silahkan pilih menu : ")

    if pilihan == "1":
        daftar_minuman() # Menampilkan fungsi daftar minuman

    elif pilihan == "2":
        daftar_makanan() # Menampilkan fungsi daftar makanan

    elif pilihan == "3":
        while True: # Loop while untuk menambah pesanan
            print("1. Lihat Menu Minuman")
            print("2. Lihat Menu Makanan")
            print("3. Kembali ke Menu Utama")
            tulis_menu = input("Pilih Menu (1-3): ") #membuat variabel tulis_menu untuk input

            # Pilihan menu
            if tulis_menu == "1":
                menu_terpilih = daftar_minuman()
            elif tulis_menu == "2":
                menu_terpilih = daftar_makanan()
            elif tulis_menu == "3":
                break # Keluar dari loop dan kembali ke loop utama
            else:
                print("Pilihan tidak valid!")
                continue # lanjutkan loop

            pilih_menu = input("Pilih Nomor Menu atau 0 Untuk Kembali: ") #membuat variabel pilih_menu untuk input
            if pilih_menu == "0":
                continue # lanjutkan loop

            if pilih_menu in menu_terpilih:
                item = menu_terpilih[pilih_menu] #membuat variabel item untuk menyimpan menu yang dipilih
                nama = item[0] # menyimpan nama menu
                harga = item[1] # menyimpan harga menu
                jumlah = int(input(f"Masukkan jumlah {nama}: ")) #membuat variabel jumlah untuk input

                total_sementara = harga * jumlah # operasi matematika total
                keranjang.append([nama, harga, jumlah, total_sementara]) # menambahkan menu ke keranjang
                print(f"{nama} ({jumlah}) x{harga:,} = Rp{total_sementara:,}")

                #Untuk  menanyakan apakah ingin menambahkan menu lagi
                while True:
                    tambah = input("\nIngin tambah pesanan lagi? (Y/N): ") #membuat variabel tambah untuk input
                    if tambah == 'Y':
                        break # kembali ke loop pilih menu
                    elif tambah == 'N':
                        break # keluar dari loop
                    else:
                        print("Pilih 'y' untuk Ya atau 'n' untuk Tidak")

                if tambah == 'N':
                    break # keluar dari loop untuk kembali ek menu utama
            else:
                print("Menu tidak ditemukan!")


    elif pilihan == "4":
        print("\n-----------PEMBAYARAN------------")
        if not keranjang: # jika keranjang kosong
            print("Keranjang kosong!\n")
        else:
            total_sementara = sum(item[3] for item in keranjang) # menghitung total harga
            for item in keranjang:
                print(f"{item[0]} ({item[1]})x{item[2]} = Rp{item[3]:,}")
            print(f"Total Belanja: Rp{total_sementara:,}")

            bayar = int(input("Masukkan jumlah uang: Rp")) #membuat variabel bayar untuk input
            if bayar >= total_sementara:
                kembalian = bayar - total_sementara # operasi matematika kembalian
                struk() # memanggil fungsi struk

    elif pilihan == "5":
        print("\nTerima kasih telah berbelanja di Japanese Restaurant Sudirman")
        break # keluar dari loop dan program selesai






