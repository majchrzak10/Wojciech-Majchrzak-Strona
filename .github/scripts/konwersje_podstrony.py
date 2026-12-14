# Jednorazowo: kod Google Ads (konto 675-538-5893) na podstronach miejscowości.
# Dopisuje config AW i liczenie kliknięć w telefon / e-mail. Przerywa bez zmian,
# jeśli kotwica nie występuje dokładnie raz albo kod już jest.
import sys
AW = "AW-18634425515"
SKRYPT = ("<script>\n  // Google Ads: klikniecia w numer telefonu i e-mail (konwersje pomocnicze)\n"
  "  document.addEventListener('click', function (e) {\n"
  "    var a = e.target.closest && e.target.closest('a[href^=\"tel:\"], a[href^=\"mailto:\"]');\n"
  "    if (!a || typeof gtag !== 'function') return;\n"
  "    var tel = a.getAttribute('href').indexOf('tel:') === 0;\n"
  "    gtag('event', 'conversion', {'send_to': '" + AW + "/' + (tel ? 'zsfiCKbEn8wdEKuJy7VF' : 'apoOCKnEn8wdEKuJy7VF')});\n"
  "  }, true);\n</script>\n</body>")
ZMIANY = [("gtag('config', 'G-9WDH4TLEL2');", "gtag('config', 'G-9WDH4TLEL2');\n  gtag('config', '" + AW + "');"),
          ("</body>", SKRYPT)]
bledy = 0
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    if AW in s:
        print(f"POMINIĘTO (kod już jest): {p}"); continue
    zle = [old for old, _ in ZMIANY if s.count(old) != 1]
    if zle:
        print(f"BŁĄD {p}: kotwice nie występują dokładnie raz: {zle}"); bledy += 1; continue
    for old, new in ZMIANY: s = s.replace(old, new)
    open(p, "w", encoding="utf-8").write(s); print(f"OK: {p}")
sys.exit(1 if bledy else 0)
