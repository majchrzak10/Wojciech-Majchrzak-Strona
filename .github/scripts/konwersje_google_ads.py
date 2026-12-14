# Jednorazowo: dopisuje do index.html kod konwersji Google Ads (konto 675-538-5893).
# Zmienia tylko 3 miejsca; przerywa, jeśli któreś nie występuje dokładnie raz
# albo jeśli kod Google Ads już jest na stronie.
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "AW-18634425515" in s:
    sys.exit("Kod Google Ads już jest w index.html. Przerywam bez zmian.")

AW = "AW-18634425515"
zmiany = [
    ("gtag('config', 'G-9WDH4TLEL2');",
     "gtag('config', 'G-9WDH4TLEL2');\n  gtag('config', '" + AW + "');"),
    ("if (response.ok) {",
     "if (response.ok) {\n        gtag('event', 'conversion', {'send_to': '" + AW + "/tCD6CKPEn8wdEKuJy7VF', 'value': 300.0, 'currency': 'PLN'});"),
    ("</body>",
     "<script>\n  // Google Ads: klikniecia w numer telefonu i e-mail (konwersje pomocnicze)\n"
     "  document.addEventListener('click', function (e) {\n"
     "    var a = e.target.closest && e.target.closest('a[href^=\"tel:\"], a[href^=\"mailto:\"]');\n"
     "    if (!a || typeof gtag !== 'function') return;\n"
     "    var tel = a.getAttribute('href').indexOf('tel:') === 0;\n"
     "    gtag('event', 'conversion', {'send_to': '" + AW + "/' + (tel ? 'zsfiCKbEn8wdEKuJy7VF' : 'apoOCKnEn8wdEKuJy7VF')});\n"
     "  }, true);\n</script>\n</body>"),
]
for old, new in zmiany:
    n = s.count(old)
    if n != 1:
        sys.exit(f"Oczekiwano 1 wystąpienia {old!r}, jest {n}. Przerywam bez zmian.")
for old, new in zmiany:
    s = s.replace(old, new)
open(p, "w", encoding="utf-8").write(s)
print("OK: dodano kod konwersji Google Ads (3 miejsca).")
