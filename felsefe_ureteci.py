#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyumun Sonsuz Felsefe Üreteci
Hiçbir işe yaramaz ama çok ciddi görünür.
"""

import random
import time
import base64

# Gizli siyasi mesaj (base64 ile saklı)
# Çözülünce: 'Siyaset, çay demlemekten daha karmaşıktır ama ikisi de acıdır.'
gizli = base64.b64decode("U2l5YXNldCwgw6dheSBkZW1sZW1la3RlbiBkYWhhIGthcm1hxZ/EsWt0xLFyIGFtYSBpa2lzaSBkZSBhY8SxZMSxci4=").decode('utf-8')

konular = [
    "Varlık",
    "Yokluk",
    "Çay",
    "Zaman",
    "Kayyum",
    "Sonsuzluk",
    "Saçmalık",
    "Ciddiyet"
]

fiiller = [
    "düşünülmelidir",
    "sorgulanmalıdır",
    "abartılmalıdır",
    "unutulmalıdır",
    "kayyum onaylamalıdır"
]

def felsefe_uret():
    konu = random.choice(konular)
    fiil = random.choice(fiiller)
    return f"{konu}, {fiil}. Bu yüzden evren dönüyor (ya da dönmüyor)."

def main():
    print("Kayyumun Sonsuz Felsefe Üretecisi başlatılıyor...")
    print("Uyarı: Bu program hiçbir sorunu çözmez.")
    print("Gizli mesaj yüklendi (görünmüyor).\n")
    
    sayac = 0
    while True:
        print(f"[{sayac}] {felsefe_uret()}")
        sayac += 1
        time.sleep(random.uniform(1.5, 4.0))  # Abartılı yavaşlık
        if sayac % 10 == 0:
            print(f"\n--- {sayac}. felsefe tamamlandı. Devam? (Evet, devam.) ---\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nFelsefe üretimi durduruldu. Kayyum memnun.")
        print(f"Gizli mesaj: {gizli}")  # Sadece çıkışta göster, hala gizli sayılır
