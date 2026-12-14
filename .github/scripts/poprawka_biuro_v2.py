# Druga poprawka: tylko nowy numer wersji zdjęcia biura (żeby przeglądarki pobrały poprawione zdjęcie).
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
old, new = "budynek.webp?v=2026-12-14b\"", "budynek.webp?v=2026-12-14c\""
if s.count(old) != 1:
    sys.exit(f"Oczekiwano 1 wystąpienia {old}, jest {s.count(old)}. Przerywam.")
open(p, "w", encoding="utf-8").write(s.replace(old, new))
print("OK: nowy numer wersji zdjęcia.")
