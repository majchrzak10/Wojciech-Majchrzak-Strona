# Jednorazowo: Cookiebot (Domain Group fb3eb25d-56f3-42e4-a7a5-f76dc92418a9) zamiast starego banera.
# Kolejnosc wg Cookiebot: Consent Mode (ignore) -> GTM (ignore) -> Cookiebot.
# Przerywa bez zmian w danym pliku, jesli cokolwiek nie pasuje; kod wyjscia 1 = nic nie wysylamy.
import re, sys
CBID = "fb3eb25d-56f3-42e4-a7a5-f76dc92418a9"
CB = ('\n<!-- Cookiebot CMP -->\n<script id="Cookiebot" src="https://consent.cookiebot.com/uc.js" '
      'data-cbid="' + CBID + '" data-blockingmode="auto" type="text/javascript"></script>')
GTAG = '<script async src="https://www.googletagmanager.com/gtag/js?id=G-9WDH4TLEL2"></script>'
GTM = '<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K87C38H8"></script>'
HIDE = '<style>#cookie-banner{display:none!important}</style>\n</head>'
RESTORE = re.compile(r"\n[ \t]*(// Przywróć zgodę[^\n]*\n[ \t]*)?if \(localStorage\.getItem\('cookie-consent'\) === 'accepted'\) (\{\s*gtag\('consent', 'update', \{[^{}]*\}\);\s*\}|gtag\('consent', 'update', \{[^{}]*\}\);)")

def patch(s):
    if CBID in s: return None, "kod Cookiebot juz jest"
    for a, n in [(GTAG, 1), (GTM, 1), ("gtag('consent', 'default', {", 1), ("</head>", 1)]:
        if s.count(a) != n: return None, f"kotwica {a[:50]!r} wystepuje {s.count(a)}x"
    if len(RESTORE.findall(s)) != 1: return None, f"przywracanie zgody z localStorage: {len(RESTORE.findall(s))}x"
    s = s.replace(GTAG, GTAG.replace('<script async', '<script data-cookieconsent="ignore" async'))
    i = s.index("gtag('consent', 'default', {"); j = s.rfind("<script>", 0, i)
    if j < 0 or "</script>" in s[j:i]: return None, "nie znaleziono <script> z consent default"
    s = s[:j] + '<script data-cookieconsent="ignore">' + s[j+len("<script>"):]
    s = s.replace("gtag('consent', 'default', {", "gtag('consent', 'default', { 'wait_for_update': 500,")
    s = RESTORE.sub("", s, count=1)
    s = s.replace(GTM, GTM.replace('<script async', '<script data-cookieconsent="ignore" async') + CB)
    s = s.replace("</head>", HIDE)
    return s, "OK"

bledy = 0
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    new, msg = patch(s)
    if new is None:
        print(f"{'POMINIĘTO' if 'juz jest' in msg else 'BŁĄD'} {p}: {msg}"); bledy += ('juz jest' not in msg); continue
    open(p, "w", encoding="utf-8").write(new); print(f"OK: {p}")
sys.exit(1 if bledy else 0)
