# Trekning

Trekker quizlag til julebordet, live på storskjerm.

## Bruk

1. Rediger `ansatte.txt`: én person per linje, linjer som starter med `#` ignoreres.
2. Åpne `index.html` (juletema med snø, lysslynge og bjellelyd) eller `vanlig.html` (nøktern versjon) i en nettleser.
   - Via GitHub Pages eller en lokal webserver leses `ansatte.txt` automatisk.
   - Åpnet direkte fra disk (dobbeltklikk) blokkerer nettleseren dette. Da dukker det opp en
     boks der du drar inn eller velger `ansatte.txt`.
3. Klikk bort dem som ikke er med, velg antall lag og eventuelt endre lagnavn.
4. Start trekningen.

| Tast         | Handling                        |
|--------------|---------------------------------|
| Mellomrom    | Trekk neste                     |
| A            | Trekk resten automatisk         |
| F            | Fullskjerm                      |
| M            | Lyd av/på (bare `index.html`)   |

## Regler

- Hele fordelingen bestemmes når du trykker «Start trekningen». Animasjonen bare avslører den.
- Tilfeldigheten kommer fra `crypto.getRandomValues`, ikke `Math.random`.
- Lagstørrelsene avviker med maks én person. Hvilke lag som får den ekstra personen er også tilfeldig.
- Med «Trekk kapteiner først» får hvert lag sin kaptein før resten trekkes.

## GitHub Pages

Settings → Pages → Deploy from a branch → `main` / root. Siden blir da tilgjengelig på
`https://<bruker>.github.io/trekning/`.

## Reserve: Python

`trekning.py` gjør samme fordeling i terminalen:

```bash
python trekning.py --ikke "Tom" "Liv" --sakte
```
