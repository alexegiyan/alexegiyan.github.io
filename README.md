# Sito personale di Alex Egiyan Studio

Sito pubblico, destinato a GitHub Pages su https://alexegiyan.github.io (repository `alexegiyan/alexegiyan.github.io`).

## Come si modifica

- I testi in italiano e in inglese stanno in `genera.py`, nel dizionario `TESTI`.
- Dopo ogni modifica si esegue `python3 genera.py`: riscrive `index.html` e `en/index.html`.
- Lo stile sta in `assets/style.css`. Carattere: Bricolage Grotesque (licenza OFL in `assets/fonts/OFL.txt`), incorporato nel sito.
- Le icone vengono da tabler.io/icons e sono dentro `genera.py`.

## Regole

- Nessun cookie e nessuna risorsa esterna: niente banner di consenso.
- Contatto solo telefono e WhatsApp. Nessun prezzo sul sito pubblico.
- CacciaOil può comparire tra i lavori solo dopo l'ok del titolare.
- La partita IVA nel piè di pagina resta: è obbligatoria sul sito di un'attività con partita IVA.

## Pubblicazione

Si carica nel repository tutto tranne `genera.py` e `README.md` (possono anche restare, non danno fastidio). Il file `.nojekyll` serve a GitHub Pages per servire i file così come sono.
