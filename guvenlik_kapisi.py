print("=== KOD-ASİSTAN: AKILLI GÜVENLİK KAPISI SİSTEMİ ===")

rol = input("Lütfen rolünüzü küçük harfle giriniz (Yönetici/Personel): ").strip().lower()

if rol == "yönetici":
    print("\nErişim izni verildi. Hoş Geldiniz Sayın Yönetici.")

elif rol == "personel":
    guvenlik_derecesi = int(input("Lütfen güvenlik derecenizi giriniz (Sayısal): "))

    if guvenlik_derecesi >= 3:
        print("\nErişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
    else:
        print("\nErişim engellendi. Yetersiz güvenlik derecesi!")

else:
    print("\nHatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")


    