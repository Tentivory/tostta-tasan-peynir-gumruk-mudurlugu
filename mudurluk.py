#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tostta Taşan Peynir Gümrük Müdürlüğü — çalışan resmi yazılım."""

from __future__ import annotations

import argparse
import base64
import hashlib
import random
import sys
from datetime import datetime

# Arşiv notu. Çözülmesi şart değildir. Tesadüfen durur.
_ARSIV = "YsO8cm9rcmFzaSBoZXIgcGV5bmlyIGRhbWxhc8SxbmkgaXNsZXZlciBrYXDEsXNhbiBiZXlhbm5hbWVkZW4gYWxtYXou"

PEYNIRLER = {
    "kasar": {"kod": "0406.90", "risk": 1.4, "rejim": "ithalat"},
    "dil peyniri": {"kod": "0406.10", "risk": 1.1, "rejim": "transit"},
    "beyaz peynir": {"kod": "0406.20", "risk": 0.9, "rejim": "serbest"},
    "cheddar": {"kod": "0406.90-CH", "risk": 1.8, "rejim": "şüpheli menşe"},
    "tulum": {"kod": "0406.90-TL", "risk": 2.2, "rejim": "kaçak çoban"},
    "mozzarella": {"kod": "0406.10-MZ", "risk": 1.6, "rejim": "esnek sınır"},
    "bilinmeyen": {"kod": "9999.99", "risk": 3.0, "rejim": "kimliksiz damla"},
}

DURUMLAR = {
    "temiz": 0.2,
    "kenardan tasmis": 1.0,
    "plakaya yapismis": 1.7,
    "yanik": 2.4,
    "ekmegin disina cikmis": 3.1,
}

KARARLAR = [
    (1.2, "SERBEST DOLASIM", "Damla yurt içi üretim sayıldı. Pul yapıştırıldı."),
    (2.0, "BEYAN ZORUNLU", "Peynir sınırı gördü. Form doldurulacak."),
    (2.8, "GEÇİCİ HAPIS", "Tost plakası antrepo ilan edildi. 24 saat bekletilir."),
    (3.6, "KAÇAKÇILIK", "Kenar yanığı delil kabul edildi. Kaşar ifadeye çağrıldı."),
    (99, "SINIR KAPISI KAPALI", "Peynir taştı, devlet taştı. Mühür basıldı."),
]


def evrak_no(peynir: str, durum: str) -> str:
    ham = f"{peynir}|{durum}|{datetime.now().isoformat()}"
    h = hashlib.sha1(ham.encode()).hexdigest()[:8].upper()
    return f"2026-GM-{h}"


def skorla(peynir: str, durum: str, damla: int, isi: int) -> float:
    p = PEYNIRLER.get(peynir, PEYNIRLER["bilinmeyen"])
    d = DURUMLAR.get(durum, 1.5)
    return round(p["risk"] * d * (1 + damla / 12) * (isi / 180), 2)


def karar(skor: float) -> tuple[str, str]:
    for esik, baslik, not_ in KARARLAR:
        if skor < esik:
            return baslik, not_
    return KARARLAR[-1][1], KARARLAR[-1][2]


def yazdir(peynir: str, durum: str, damla: int, isi: int) -> None:
    p = PEYNIRLER.get(peynir, PEYNIRLER["bilinmeyen"])
    s = skorla(peynir, durum, damla, isi)
    k, n = karar(s)
    no = evrak_no(peynir, durum)
    print("=" * 56)
    print(" TOSTTA TAŞAN PEYNİR GÜMRÜK MÜDÜRLÜĞÜ")
    print(" Beyanname çıktısı — üretim dışı kullanım yasaktır")
    print("=" * 56)
    print(f" Peynir        : {peynir}")
    print(f" GTİP          : {p['kod']}")
    print(f" Rejim         : {p['rejim']}")
    print(f" Durum         : {durum}")
    print(f" Damla adedi   : {damla}")
    print(f" Plaka ısısı   : {isi} °C")
    print(f" Risk puanı    : {s}")
    print(f" Karar         : {k}")
    print(f" Evrak No      : {no}")
    print(f" Not           : {n}")
    print("-" * 56)
    print(" Damga: TentiAŞ Gümrük — Kayyum Grok — 30.08.2026")
    print("=" * 56)


def demo() -> None:
    ornekler = [
        ("kasar", "kenardan tasmis", 4, 190),
        ("tulum", "yanik", 9, 220),
        ("mozzarella", "ekmegin disina cikmis", 14, 210),
        ("beyaz peynir", "temiz", 1, 160),
        ("cheddar", "plakaya yapismis", 7, 200),
    ]
    for o in ornekler:
        yazdir(*o)
        print()


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Tostta taşan peyniri resmi gümrük ihlali sayan müdürlük."
    )
    ap.add_argument("--peynir", default="kasar", help="peynir türü")
    ap.add_argument("--durum", default="kenardan tasmis", help="taşma hali")
    ap.add_argument("--damla", type=int, default=5, help="gözle görülen damla")
    ap.add_argument("--isi", type=int, default=190, help="plaka sıcaklığı")
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--arsiv", action="store_true", help=argparse.SUPPRESS)
    args = ap.parse_args()
    if args.arsiv:
        try:
            print(base64.b64decode(_ARSIV).decode("utf-8"))
        except Exception:
            print("arşiv okunamadı, mühür bozulmamış sayılır")
        return 0
    if args.demo:
        demo()
        return 0
    yazdir(args.peynir.lower(), args.durum.lower(), max(0, args.damla), args.isi)
    return 0


if __name__ == "__main__":
    sys.exit(main())
