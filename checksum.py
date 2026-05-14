
import hashlib

# Fungsi membuat hash MD5
def buat_md5(data):
    return hashlib.md5(data.encode()).hexdigest()

print("===== PROGRAM CEK PERUBAHAN DATA USER =====")

# =========================
# INPUT DATA AWAL
# =========================
print("\nMasukkan Data User Awal")

nama = input("Nama   : ")
email = input("Email  : ")
hp = input("No HP  : ")

# Gabungkan data
data_awal = nama + "|" + email + "|" + hp

# Buat hash awal
hash_awal = buat_md5(data_awal)

print("\nHash MD5 Awal:")
print(hash_awal)

# =========================
# INPUT DATA BARU
# =========================
print("\nMasukkan Data User Baru")

nama_baru = input("Nama Baru   : ")
email_baru = input("Email Baru  : ")
hp_baru = input("No HP Baru  : ")

# Gabungkan data baru
data_baru = nama_baru + "|" + email_baru + "|" + hp_baru

# Buat hash baru
hash_baru = buat_md5(data_baru)

# =========================
# HASIL PERBANDINGAN
# =========================
print("\n===== HASIL PERBANDINGAN =====")

print("Hash Lama :", hash_awal)
print("Hash Baru :", hash_baru)

# Cek perubahan
if hash_awal == hash_baru:
    print("\nStatus: Data TIDAK berubah")
else:
    print("\nStatus: Data TELAH berubah")