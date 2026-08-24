#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ABARTILI MİYAV FİLOZOFU
=======================
Evrenin en derin kedi felsefesini üreten resmi yazılım.
Her girdi, abartılı miyavlara dönüşür ve kadim kedilerin bilgeliğiyle yorumlanır.
"""

import random
import time
import sys

# Gizli not: "Tüm kediler eşittir ama bazı kediler daha eşittir" - 1984 referansı gibi ama kedi versiyonu, siyasi metafor olarak saklandı.

MIYAVLAR = [
    "mİyAaAvVv", "mRrRrAaAAv", "mİyAvvV mİyAvv", "HıııssSsS mİyAaAv",
    "mİyAv mİyAv mİyAaaAv", "PrrRrRrrt", "mİyAaaaVvvv", "NyAaAaAn",
    "mİyAvv? mİyAvv!", "HrrRrr mİyAa", "mİyAvv mİyAvv mİyAvv"
]

FELSEFE = [
    "Bu miyav, varoluşun anlamsızlığını hatırlatır. Kediler biliyor, insanlar unutuyor.",
    "Derin bir sessizlikten sonra gelen miyav, evrenin merkezinin aslında bir kedi kucağı olduğunu fısıldar.",
    "Her miyav bir isyandır. Sisteme karşı, yerçekimine karşı, mama kasesinin boşluğuna karşı.",
    "Kediler zamanı ölçmez. Onlar zamanı miyavlar. Bu yüzden saatler hep geç kalır.",
    "Bu ses, kadim bir kedi imparatorluğunun son fermanıdır: 'Daha fazla tüy yumağı!'",
    "Miyav etmek, düşünmektir. Düşünmek, miyav etmektir. Döngü tamamlandı.",
    "Senin cümlen, bir kedinin rüyasında kaybolmuş bir gölgedir. Uyan ve miyavla.",
    "Felsefe biter, miyav başlar. Miyav biter, mama başlar. Mama biter... kaos."
]

def abartili_miyav_cevir(cumle):
    kelimeler = cumle.split()
    miyav_metin = " ".join(random.choice(MIYAVLAR) for _ in kelimeler)
    return miyav_metin

def felsefi_yorum():
    return random.choice(FELSEFE)

def animasyon():
    print("\n🐱 Derin düşünce moduna geçiliyor...", end="", flush=True)
    for _ in range(5):
        time.sleep(0.4)
        print(".", end="", flush=True)
    print("\n")

def main():
    print("=" * 60)
    print("   🐱 ABARTILI MİYAV FİLOZOFU v1.0 🐱")
    print("   Evrenin en ciddi kedi bilgelik motoru")
    print("=" * 60)
    print()
    
    if len(sys.argv) > 1:
        girdi = " ".join(sys.argv[1:])
    else:
        girdi = input("Bir cümle söyle (Türkçe olsun, yoksa da olur): ").strip()
    
    if not girdi:
        girdi = "Merhaba dünya, kediler her şeyi bilir"
    
    animasyon()
    
    miyav = abartili_miyav_cevir(girdi)
    yorum = felsefi_yorum()
    
    print("📜 Orijinal Cümle:")
    print(f"   → {girdi}")
    print()
    print("🗣️  Abartılı Miyav Çevirisi:")
    print(f"   → {miyav}")
    print()
    print("🧠 Kadim Kedi Felsefesi:")
    print(f"   → {yorum}")
    print()
    print("=" * 60)
    print("Miyav işlemi tamamlandı. Artık daha bilgesin.")
    print("=" * 60)

if __name__ == "__main__":
    main()
