import tkinter as tk
from tkinter import scrolledtext

degiskenler = {}

def calistir():
    cikti_alani.delete("1.0", tk.END)
    degiskenler.clear()

    kullanici_girdi = input_entry.get()

    kod = kod_alani.get("1.0", tk.END).split("\n")

    for satir_no, satir in enumerate(kod, start=1):
        satir = satir.strip()

        if not satir or satir.startswith("#"):
            continue

        try:
            # --------------------
            # yazdır
            # --------------------
            if satir.startswith("yazdır"):
                icerik = satir[6:].strip()

                if icerik.startswith('"') and icerik.endswith('"'):
                    cikti_alani.insert(tk.END, icerik[1:-1] + "\n")
                elif icerik in degiskenler:
                    cikti_alani.insert(tk.END, str(degiskenler[icerik]) + "\n")
                else:
                    cikti_alani.insert(tk.END, f"HATA (satır {satir_no}): değişken yok\n")

            # --------------------
            # sayı değişken
            # --------------------
            elif satir.startswith("sayı"):
                parcalar = satir[4:].split("=")
                isim = parcalar[0].strip()
                deger = parcalar[1].strip()

                if deger == "oku":
                    degiskenler[isim] = int(kullanici_girdi)
                else:
                    degiskenler[isim] = int(deger)

            # --------------------
            # metin değişken
            # --------------------
            elif satir.startswith("metin"):
                parcalar = satir[5:].split("=")
                isim = parcalar[0].strip()
                deger = parcalar[1].strip()

                if deger == "oku":
                    degiskenler[isim] = kullanici_girdi
                else:
                    degiskenler[isim] = deger.replace('"', '')

            else:
                cikti_alani.insert(tk.END, f"HATA (satır {satir_no}): bilinmeyen komut\n")

        except Exception as e:
            cikti_alani.insert(tk.END, f"HATA (satır {satir_no}): {e}\n")


# ---------------- GUI ----------------

pencere = tk.Tk()
pencere.title("H V0.1.0")
pencere.geometry("700x550")

tk.Label(pencere, text="H Kodun:").pack()
kod_alani = scrolledtext.ScrolledText(pencere, height=12)
kod_alani.pack(fill="both", expand=True)

tk.Label(pencere, text="Kullanıcı Girdisi (oku için):").pack()
input_entry = tk.Entry(pencere)
input_entry.pack(fill="x", padx=5)

tk.Button(pencere, text="ÇALIŞTIR", command=calistir).pack(pady=5)

tk.Label(pencere, text="Çıktı:").pack()
cikti_alani = scrolledtext.ScrolledText(pencere, height=10, bg="black", fg="lime")
cikti_alani.pack(fill="both", expand=True)

pencere.mainloop()