def nilai_ke_bobot(nilai):
    if nilai == "A":
        return 4
    elif nilai == "B":
        return 3
    elif nilai == "C":
        return 2
    elif nilai == "D":
        return 1
    else:
        return 0

jumlah_mahasiswa = int(input("Masukkan jumlah mahasiswa: "))

total_ipk_kelas = 0

for i in range(jumlah_mahasiswa):
    print("\nMahasiswa ke-", i + 1)
    nama = input("Nama mahasiswa: ")
    jumlah_mk = int(input("Jumlah mata kuliah: "))

    total_nilai = 0
    total_sks = 0

    for j in range(jumlah_mk):
        print("\nMata kuliah", j + 1)
        nama_mk = input("Nama mata kuliah: ")
        sks = int(input("SKS: "))
        nilai = input("Nilai (A/B/C/D/E): ").upper()

        bobot = nilai_ke_bobot(nilai)

        total_nilai += bobot * sks
        total_sks += sks

    ipk = total_nilai / total_sks

    print(f"\nIPK {nama} = {ipk:.2f}")

    total_ipk_kelas += ipk

rata_rata_ipk = total_ipk_kelas / jumlah_mahasiswa

print("\n===== HASIL AKHIR =====")
print(f"Rata-rata IPK kelas = {rata_rata_ipk:.2f}")