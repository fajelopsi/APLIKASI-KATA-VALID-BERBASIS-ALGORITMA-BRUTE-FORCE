import itertools
import json

# 🔹 Fungsi pembersih kata dari spasi di depan/belakang dan huruf besar
def bersihkan(kata):
    return kata.strip().lower() if isinstance(kata, str) else ""

# 🔹 Load file JSON dan ambil list dari key "dictionary"
with open("dictionary_JSON.json", "r", encoding="utf-8") as f:
    data = json.load(f)

entri_kamus = data["dictionary"]  # akses list di dalam key "dictionary"

# 🔹 Ambil semua kata dari field "word", bersihkan, dan buang yang kosong
kamus = set(
    bersihkan(entry["word"])
    for entry in entri_kamus
    if "word" in entry and isinstance(entry["word"], str)
)
kamus = set(k for k in kamus if k)

# 🔹 Fungsi untuk mencari anagram valid
def cari_anagram_valid(kata):
    huruf = list(kata.lower())
    permutasi = set("".join(p) for p in itertools.permutations(huruf))

    hasil_valid = []
    for p in sorted(permutasi):
        if p in kamus:
            print(f"✅ {p} ditemukan di kamus")
            hasil_valid.append(p)
        else:
            print(f"❌ {p} tidak ditemukan")
    return hasil_valid

# 🔹 Input dari pengguna
while True:
    kata_input = input("\nMasukkan kata yang ingin dianagramkan (atau ketik 'exit' untuk keluar): ").strip().lower()
    if kata_input in ["exit", "keluar"]:
        print("Terima kasih! Program selesai.")
        break

    anagram_valid = cari_anagram_valid(kata_input)

    print("\n🔍 Anagram valid dari kata:", kata_input)
    if anagram_valid:
        for kata in anagram_valid:
            print("-", kata)
    else:
        print("Tidak ditemukan anagram valid.")