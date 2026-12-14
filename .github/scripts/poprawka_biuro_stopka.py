# Minimalna poprawka żywego index.html: nowa wersja zdjęcia biura + wyrównanie stopki.
# Zmienia tylko te dwie rzeczy; jeśli plik wygląda inaczej niż oczekiwano, przerywa.
import sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
old_img = "budynek.webp?v=2026-10-08"
new_img = "budynek.webp?v=2026-12-14"
css = ('<style id="poprawka-stopka-2026-12-14">'
       '.footer-copy{text-align:left}'
       '@media (max-width:768px){.footer-copy{text-align:center}}'
       '</style>\n')
if "poprawka-stopka-2026-12-14" in s:
    sys.exit("Poprawka jest już na serwerze, nic nie robię.")
if s.count(old_img) != 1:
    sys.exit(f"Oczekiwano 1 wystąpienia {old_img}, jest {s.count(old_img)}. Przerywam.")
if s.count("</head>") != 1:
    sys.exit("Nie znaleziono jednoznacznie </head>. Przerywam.")
s = s.replace(old_img, new_img).replace("</head>", css + "</head>")
open(p, "w", encoding="utf-8").write(s)
print("OK: podmieniono adres zdjęcia i dodano styl stopki.")
