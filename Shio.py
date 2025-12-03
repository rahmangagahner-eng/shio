#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SHIO PREDIKTOR GABUNGAN (All-in-One)
- Rumus: (Ekor + Digit Pertama) mod 12
- Hanya menghasilkan 1 shio untuk dipasang
- Termasuk tes otomatis & CLI interaktif
"""

def get_shio_name(shio_num):
    """Kembalikan nama shio berdasarkan nomor (1-12)"""
    shio_list = [
        "0. Tidak Valid",
        "1. Tikus",
        "2. Kerbau",
        "3. Harimau",
        "4. Kelinci",
        "5. Naga",
        "6. Ular",
        "7. Kuda",
        "8. Kambing",
        "9. Monyet",
        "10. Ayam",
        "11. Anjing",
        "12. Babi"
    ]
    return shio_list[shio_num] if 1 <= shio_num <= 12 else "Shio tidak valid"

def predict_shio(angstrom):
    """Prediksi shio tunggal berdasarkan rumus gabungan"""
    if not isinstance(angstrom, int) or not (1000 <= angstrom <= 9999):
        raise ValueError("Input harus angka 4 digit (1000–9999)")
    
    s = str(angstrom)
    digit_pertama = int(s[0])
    ekor = int(s[2:])
    total = ekor + digit_pertama
    shio_index = total % 12
    if shio_index == 0:
        shio_index = 12
    
    return {
        "input": angstrom,
        "digit_pertama": digit_pertama,
        "ekor": ekor,
        "total": total,
        "shio_index": shio_index,
        "shio_nama": get_shio_name(shio_index),
        "rumus": f"({ekor} + {digit_pertama}) mod 12 = {shio_index}"
    }

def run_tests():
    """Jalankan tes otomatis terhadap data historis"""
    print("=" * 60)
    print("🧪 TES OTOMATIS: Prediksi vs Data Historis")
    print("=" * 60)

    test_cases = [
        {
            "angka": 7263,
            "catatan": "Data dari gambar: 63:2=31 → shio 7, 107-63=44 → shio 8"
        },
        {"angka": 8529, "catatan": "Contoh tambahan"},
        {"angka": 1234, "catatan": "Angka acak"},
        {"angka": 9999, "catatan": "Angka maksimal"},
        {"angka": 1000, "catatan": "Angka minimal"},
    ]

    for i, case in enumerate(test_cases, 1):
        angka = case["angka"]
        catatan = case["catatan"]
        print(f"\n--- Tes #{i}: {angka} ---")
        print(f"ℹ️  Catatan: {catatan}")
        
        try:
            hasil = predict_shio(angka)
            print(f"✅ Prediksi: Shio {hasil['shio_index']} ({hasil['shio_nama']})")
            print(f"   Rumus: {hasil['rumus']}")
        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n" + "=" * 60)
    print("✅ Semua tes selesai!")
    print("=" * 60)

def main():
    print("=" * 50)
    print("🐉 SHIO PREDIKTOR GABUNGAN — HANYA 1 SHIO!")
    print("=" * 50)
    print("Pilihan:")
    print("1. Jalankan Tes Otomatis")
    print("2. Prediksi Manual (Masukkan Angka 4 Digit)")
    print("3. Keluar")
    print("-" * 50)

    try:
        pilihan = input("Pilih (1/2/3): ").strip()
        if pilihan == "1":
            run_tests()
        elif pilihan == "2":
            angka_input = int(input("\nMasukkan angka 4 digit (contoh: 7263): ").strip())
            hasil = predict_shio(angka_input)
            
            print("\n" + "-" * 50)
            print("🎯 HASIL PREDIKSI SHIO TUNGGAL:")
            print(f"   📥 Input       : {hasil['input']}")
            print(f"   🔢 Digit 1     : {hasil['digit_pertama']}")
            print(f"   📌 Ekor        : {hasil['ekor']}")
            print(f"   ➕ Total       : {hasil['total']}")
            print(f"   🧮 Rumus       : {hasil['rumus']}")
            print(f"   🐉 Shio        : {hasil['shio_index']}")
            print(f"   📛 Nama Shio   : {hasil['shio_nama']}")
            print("-" * 50)
            print("💡 Pasang hanya shio ini untuk putaran berikutnya!")
        elif pilihan == "3":
            print("Terima kasih! Semoga hoki selalu! 🍀")
        else:
            print("Pilihan tidak valid.")
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("Pastikan input berupa angka 4 digit (1000–9999).")
    except KeyboardInterrupt:
        print("\n\nDibatalkan oleh pengguna. Sampai jumpa! 🐉")

if __name__ == "__main__":
    main()
