#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Yeni başlayanlar için basit Python örnekleri
Bu dosyayı herhangi bir online IDE'de çalıştırabilirsiniz
"""

print("=" * 50)
print("PYTHON ÖRNEKLERI")
print("=" * 50)

# 1. Basit değişkenler
print("\n1. Değişkenler:")
isim = "Ahmet"
yas = 25
print(f"İsim: {isim}, Yaş: {yas}")

# 2. Matematiksel işlemler
print("\n2. Matematik:")
a = 10
b = 3
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b:.2f}")

# 3. Listeler
print("\n3. Listeler:")
meyveler = ["elma", "armut", "muz", "portakal"]
print("Meyveler:", meyveler)
print("İlk meyve:", meyveler[0])
print("Son meyve:", meyveler[-1])

# 4. Döngüler
print("\n4. For Döngüsü:")
for meyve in meyveler:
    print(f"- {meyve}")

print("\n5. While Döngüsü:")
sayac = 1
while sayac <= 5:
    print(f"Sayı: {sayac}")
    sayac += 1

# 6. Fonksiyonlar
def selamla(isim):
    return f"Merhaba {isim}!"

def toplama(x, y):
    return x + y

print("\n6. Fonksiyonlar:")
print(selamla("Ali"))
print(f"5 + 3 = {toplama(5, 3)}")

# 7. Koşullu ifadeler
print("\n7. If-Else:")
sayi = 15
if sayi > 10:
    print(f"{sayi} büyük bir sayı")
elif sayi > 5:
    print(f"{sayi} orta bir sayı")
else:
    print(f"{sayi} küçük bir sayı")

# 8. Sözlükler (Dictionary)
print("\n8. Sözlükler:")
kisi = {
    "isim": "Fatma",
    "yas": 30,
    "meslek": "Mühendis"
}
print("Kişi bilgileri:", kisi)
print(f"İsim: {kisi['isim']}")

# 9. Basit hesap makinesi
def hesap_makinesi():
    print("\n9. Basit Hesap Makinesi:")
    print("Örnek: 5 + 3 = 8")
    
    try:
        num1 = 5  # Örnek değer
        num2 = 3  # Örnek değer
        operator = "+"  # Örnek işlem
        
        if operator == "+":
            sonuc = num1 + num2
        elif operator == "-":
            sonuc = num1 - num2
        elif operator == "*":
            sonuc = num1 * num2
        elif operator == "/":
            sonuc = num1 / num2
        else:
            sonuc = "Geçersiz işlem"
        
        print(f"{num1} {operator} {num2} = {sonuc}")
    except:
        print("Hata oluştu!")

hesap_makinesi()

# 10. Basit oyun - Sayı tahmin
def sayi_tahmin_ornegi():
    print("\n10. Sayı Tahmin Oyunu (Örnek):")
    gizli_sayi = 7
    tahmin = 5
    
    print(f"Gizli sayı: {gizli_sayi}")
    print(f"Tahmininiz: {tahmin}")
    
    if tahmin == gizli_sayi:
        print("Tebrikler! Doğru tahmin!")
    elif tahmin < gizli_sayi:
        print("Daha büyük bir sayı deneyin")
    else:
        print("Daha küçük bir sayı deneyin")

sayi_tahmin_ornegi()

print("\n" + "=" * 50)
print("Örnekler tamamlandı!")
print("Bu kodu online IDE'lerde çalıştırabilirsiniz:")
print("- replit.com")
print("- onlinegdb.com")
print("- programiz.com/python-programming/online-compiler/")
print("=" * 50)