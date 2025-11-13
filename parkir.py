import math
import os
import time
import sys

# Fungsi membersihkan layar
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# Fungsi animasi mengetik
def ketik(teks, kecepatan=0.05):
    for huruf in teks:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        time.sleep(kecepatan)
    print()

# Fungsi menghitung durasi dengan dukungan hari
def hitung_durasi(waktu_masuk, waktu_keluar, hari_terlewati=0):
    jam_masuk, menit_masuk = map(int, waktu_masuk.split(":"))
    jam_keluar, menit_keluar = map(int, waktu_keluar.split(":"))

    total_masuk = jam_masuk * 60 + menit_masuk
    total_keluar = jam_keluar * 60 + menit_keluar + (hari_terlewati * 24 * 60)

    if total_keluar < total_masuk:
        total_keluar += 24 * 60  # lewat tengah malam (backup keamanan)

    durasi = total_keluar - total_masuk
    jam = durasi // 60
    menit = durasi % 60
    return jam, menit, durasi

# Fungsi menghitung biaya parkir
def hitung_biaya(durasi_menit, tarif_per_jam=5000):
    jam_terpakai = math.ceil(durasi_menit / 60)
    total_biaya = jam_terpakai * tarif_per_jam
    return total_biaya

# Fungsi perkenalan kelompok
def perkenalan_kelompok():
    clear()
    print("="*50)
    ketik("👋 Selamat datang di program kelompok kami!", 0.06)
    ketik("📚 Proyek Informatika Kelas XI-A", 0.06)
    print("="*50)
    time.sleep(1)

   # Perkenalan anggota kelompok
    ketik("\n💡 Kelompok 5: Kalkulator Durasi Parkir", 0.05)
    ketik("👥 Anggota Kelompok:", 0.05)
    ketik("   1. Ardyan Yudhanto Prakoso (6)", 0.05)
    ketik("   2. Ayyash Abdurrahman (7)", 0.05)
    ketik("   3. Caren Claressa (8)", 0.05)
    ketik("   4. Eunike Yusniar Simanjuntak (13)", 0.05)
    ketik("   5. Farel Pangaribuan (15)", 0.05)
    ketik("   6. Jalikhal Barsho Fadri (18)", 0.05)

    print("\n" + "="*50)
    ketik("🚗 Program: Kalkulator Durasi & Biaya Parkir", 0.06)
    print("="*50)
    time.sleep(1.5)

    ketik("\n✨ Bersiaplah! Program akan dimulai...", 0.07)
    time.sleep(2)
    clear()

# Program utama
def main():
    perkenalan_kelompok()
    print("="*45)
    print("\033[1;36m🚗  KALKULATOR DURASI & BIAYA PARKIR\033[0m")
    print("="*45)
    print("Masukkan waktu dalam format 24 jam (contoh: 08:30)\n")

    masuk = input("🕒 Masukkan waktu masuk  : ")
    keluar = input("🕓 Masukkan waktu keluar : ")
    hari = int(input("📅 Berapa hari kendaraan diparkir (0 jika dalam hari yang sama): "))

    print("\n⏳ Menghitung...")
    time.sleep(1.5)
    clear()

    jam, menit, durasi_menit = hitung_durasi(masuk, keluar, hari)
    biaya = hitung_biaya(durasi_menit)

    print("="*45)
    print("\033[1;34m📋  HASIL PERHITUNGAN PARKIR\033[0m")
    print("="*45)
    print(f"⏱️  Durasi Parkir : {jam} jam {menit} menit")

    # Peringatan durasi lama
    if durasi_menit >= 24 * 60:
        print("\033[1;33m⚠️  Peringatan: Durasi parkir melebihi 24 jam!\033[0m")
        print("Silakan hubungi petugas untuk konfirmasi biaya tambahan.\n")

    print(f"💰  Total Biaya   : \033[1;32mRp{biaya:,}\033[0m")
    print("="*45)
    time.sleep(1)

    # Pantun penutup dengan animasi ketik lambat
    print("\n\033[1;35m💬 Pantun Penutup:\033[0m\n")
    time.sleep(1)
    ketik("Ke Tanah Abang beli sisir", 0.10)
    ketik("Tidak lupa beli kaos oblong", 0.10)
    ketik("Hiduplah seperti tukang parkir", 0.10)
    ketik("Mobil banyak tapi tidak sombong 🚗", 0.10)
    print("\n\033[1;32mTerima kasih telah menggunakan program kami! 🙏\033[0m")

# Jalankan program
if __name__ == "__main__":
    main()
