"""Genera le pagine del sito personale di Alex Egiyan Studio.

Uso:  python3 genera.py

I testi delle due lingue stanno nel dizionario TESTI qui sotto: si modificano
qui e poi si rilancia lo script, che riscrive index.html (italiano) e
en/index.html (inglese). Lo stile sta in assets/style.css.
Le icone vengono da tabler.io/icons e sono incorporate nella pagina.
"""
import pathlib

QUI = pathlib.Path(__file__).resolve().parent

TELEFONO = "371 391 2620"
TEL_LINK = "tel:+393713912620"
WHATSAPP = "https://wa.me/393713912620"
PIVA = "01291160313"
DOMINIO = "https://alexegiyan.github.io"

ICONE = {
    "phone": '<path d="M5 4h4l2 5l-2.5 1.5a11 11 0 0 0 5 5l1.5 -2.5l5 2v4a2 2 0 0 1 -2 2a16 16 0 0 1 -15 -15a2 2 0 0 1 2 -2" />',
    "whatsapp": '<path d="M3 21l1.65 -3.8a9 9 0 1 1 3.4 2.9l-5.05 .9" /><path d="M9 10a.5 .5 0 0 0 1 0v-1a.5 .5 0 0 0 -1 0v1a5 5 0 0 0 5 5h1a.5 .5 0 0 0 0 -1h-1a.5 .5 0 0 0 0 1" />',
    "www": '<path d="M19.5 7a9 9 0 0 0 -7.5 -4a8.991 8.991 0 0 0 -7.484 4" /><path d="M11.5 3a16.989 16.989 0 0 0 -1.826 4" /><path d="M12.5 3a16.989 16.989 0 0 1 1.828 4" /><path d="M19.5 17a9 9 0 0 1 -7.5 4a8.991 8.991 0 0 1 -7.484 -4" /><path d="M11.5 21a16.989 16.989 0 0 1 -1.826 -4" /><path d="M12.5 21a16.989 16.989 0 0 0 1.828 -4" /><path d="M2 10l1 4l1.5 -4l1.5 4l1 -4" /><path d="M17 10l1 4l1.5 -4l1.5 4l1 -4" /><path d="M9.5 10l1 4l1.5 -4l1.5 4l1 -4" />',
    "robot": '<path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" />',
    "photo": '<path d="M15 8h.01" /><path d="M3 6a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v12a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-12" /><path d="M3 16l5 -5c.928 -.893 2.072 -.893 3 0l5 5" /><path d="M14 14l1 -1c.928 -.893 2.072 -.893 3 0l3 3" />',
}


def icona(nome, classe="icona"):
    return (f'<svg class="{classe}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" '
            f'aria-hidden="true">{ICONE[nome]}</svg>')


TESTI = {
    "it": {
        "percorso": "index.html",
        "radice": "",
        "titolo": "Alex Egiyan Studio, siti web e automazioni a Gorizia",
        "descrizione": "Siti web, automazioni con l'intelligenza artificiale e profili social per piccole aziende. Alex Egiyan, Gorizia.",
        "salta": "Vai al contenuto",
        "lingue": "Lingua",
        "h1": "Siti web e automazioni per piccole aziende",
        "intro": "Sono Alex Egiyan e lavoro da Gorizia. Costruisco siti chiari e veloci, collego l'intelligenza artificiale al lavoro di tutti i giorni e preparo i profili social dell'azienda.",
        "numero_nota": "Chiamami o scrivimi su WhatsApp, rispondo io.",
        "chiama": "Chiama",
        "scrivi": "Scrivi su WhatsApp",
        "cosa_h2": "Cosa faccio",
        "servizi": [
            ("www", "Siti web",
             "Siti a una o più pagine, in più lingue e pensati prima di tutto per il telefono. Non usano cookie, quindi niente banner da accettare.",
             ["Pagina unica o sito completo", "Catalogo prodotti e listino riservato", "Vendita online", "Messa online sul tuo dominio"]),
            ("robot", "Automazioni con l'intelligenza artificiale",
             "Guardo come lavorate e automatizzo i passaggi che si ripetono ogni giorno, partendo da quello che vi fa perdere più tempo.",
             ["Preventivi, ordini e magazzino", "Assistenti AI sul sito", "Risposte automatiche su WhatsApp per ristoranti e negozi", "Lettori di codici a barre"]),
            ("photo", "Social e Google",
             "Preparo i profili dell'azienda e i primi contenuti, pronti da pubblicare. Poi li gestite voi, con modelli che potete riusare.",
             ["Apertura o sistemazione dei profili", "Grafiche e modelli per i post", "Foto e video in sede", "Scheda Google con orari, foto e recensioni"]),
        ],
        "come_h2": "Come lavoriamo",
        "passi": [
            "Mi chiami o mi scrivi e in pochi minuti capiamo cosa serve.",
            "Ricevi un preventivo scritto, con prezzo e tempi fissi.",
            "Facciamo una videochiamata di circa 45 minuti per raccogliere tutto il necessario.",
            "Vedi il lavoro in anteprima e lo correggiamo insieme.",
            "Lo pubblico e ti consegno tutti i file.",
        ],
        "patti_h2": "Cosa resta sempre scritto",
        "patti": [
            "Il prezzo è deciso prima di iniziare e non cambia senza il tuo ok.",
            "Dominio e hosting restano intestati a te, senza ricarichi.",
            "A lavoro pagato, sito e codice sono tuoi.",
        ],
        "chiusura_h2": "Hai un'attività da mettere online?",
        "chiusura": "Raccontami cosa fai e cosa ti serve. La prima chiamata è gratuita.",
        "footer": f"Alex Egiyan Studio, ditta individuale di Alex Egiyan, partita IVA {PIVA}, Gorizia.",
        "privacy": "Questo sito non usa cookie e non raccoglie dati personali.",
    },
    "en": {
        "percorso": "en/index.html",
        "radice": "../",
        "titolo": "Alex Egiyan Studio, websites and automation in Gorizia, Italy",
        "descrizione": "Websites, AI automation and social media setup for small businesses. Alex Egiyan, Gorizia, Italy.",
        "salta": "Skip to content",
        "lingue": "Language",
        "h1": "Websites and automation for small businesses",
        "intro": "I'm Alex Egiyan and I work from Gorizia, Italy. I build clear, fast websites, bring artificial intelligence into everyday work and set up your company's social profiles.",
        "numero_nota": "Call me or message me on WhatsApp. You'll talk to me directly.",
        "chiama": "Call",
        "scrivi": "Message on WhatsApp",
        "cosa_h2": "What I do",
        "servizi": [
            ("www", "Websites",
             "One-page or multi-page sites, in several languages and designed for phones first. They use no cookies, so there's no banner to accept.",
             ["Single page or full website", "Product catalogue and trade price list", "Online shop", "Published on your own domain"]),
            ("robot", "AI automation",
             "I look at how you work and automate the tasks you repeat every day, starting with the one that costs you the most time.",
             ["Quotes, orders and stock", "AI assistants on your website", "Automatic WhatsApp replies for restaurants and shops", "Barcode scanners"]),
            ("photo", "Social media and Google",
             "I set up your company profiles and the first posts, ready to publish. Then you run them, with templates you can reuse.",
             ["New or refreshed profiles", "Graphics and post templates", "On-site photos and video", "Google Business Profile with hours, photos and reviews"]),
        ],
        "come_h2": "How we work",
        "passi": [
            "You call or message me and in a few minutes we work out what you need.",
            "You get a written quote with a fixed price and timeline.",
            "We have a video call of about 45 minutes to collect everything I need.",
            "You see the work in preview and we refine it together.",
            "I publish it and hand over all the files.",
        ],
        "patti_h2": "What's always in writing",
        "patti": [
            "The price is agreed before I start and never changes without your approval.",
            "Your domain and hosting stay in your name, with no markup.",
            "Once paid, the website and its code belong to you.",
        ],
        "chiusura_h2": "Want to bring your business online?",
        "chiusura": "Tell me what you do and what you need. The first call is free.",
        "footer": f"Alex Egiyan Studio, sole proprietorship of Alex Egiyan, VAT number IT{PIVA}, Gorizia, Italy.",
        "privacy": "This website uses no cookies and collects no personal data.",
    },
}


def pagina(lg):
    t = TESTI[lg]
    r = t["radice"]
    servizi = "\n".join(
        f'''      <article class="servizio">
        {icona(ic, "icona icona-servizio")}
        <h3>{titolo}</h3>
        <p>{testo}</p>
        <ul>{"".join(f"<li>{v}</li>" for v in voci)}</ul>
      </article>'''
        for ic, titolo, testo, voci in t["servizi"])
    passi = "".join(f"<li>{p}</li>" for p in t["passi"])
    patti = "".join(f"<li>{p}</li>" for p in t["patti"])
    voci_lingua = []
    for k in TESTI:
        corrente = ' aria-current="page"' if k == lg else ""
        nome = "Italiano" if k == "it" else "English"
        href = r + TESTI[k]["percorso"].replace("index.html", "")
        voci_lingua.append(
            f'<a href="{href or "./"}" hreflang="{k}" lang="{k}"{corrente}>'
            f'<img src="{r}assets/bandiere/{k}.svg" alt="" width="24" height="16">'
            f'<span>{nome}</span></a>')
    lingue = "".join(voci_lingua)
    casa = (r + t["percorso"].replace("index.html", "")) or "./"
    alt = "".join(
        f'<link rel="alternate" hreflang="{k}" href="{DOMINIO}/{TESTI[k]["percorso"].replace("index.html", "")}">'
        for k in TESTI)
    bottoni = f'''<div class="azioni">
          <a class="bottone bottone-pieno" href="{TEL_LINK}">{icona("phone")}<span>{t["chiama"]}</span></a>
          <a class="bottone" href="{WHATSAPP}" rel="noopener">{icona("whatsapp")}<span>{t["scrivi"]}</span></a>
        </div>'''
    return f'''<!DOCTYPE html>
<html lang="{lg}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["titolo"]}</title>
<meta name="description" content="{t["descrizione"]}">
<link rel="canonical" href="{DOMINIO}/{t["percorso"].replace("index.html", "")}">
{alt}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/bricolage-grotesque-latin-standard-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/style.css">
<meta name="theme-color" content="#F1F3F6">
</head>
<body>
<a class="salta" href="#contenuto">{t["salta"]}</a>
<header class="testata">
  <a class="marchio" href="{casa}">Alex Egiyan Studio</a>
  <nav class="lingue" aria-label="{t["lingue"]}">{lingue}</nav>
</header>
<main id="contenuto">
  <section class="apertura">
    <h1>{t["h1"]}</h1>
    <p class="intro">{t["intro"]}</p>
    <div class="numero-blocco">
      <a class="numero" href="{TEL_LINK}"><span>{TELEFONO}</span></a>
      <p class="numero-nota">{t["numero_nota"]}</p>
      {bottoni}
    </div>
  </section>

  <section class="sezione" aria-labelledby="cosa">
    <h2 id="cosa">{t["cosa_h2"]}</h2>
    <div class="servizi">
{servizi}
    </div>
  </section>

  <section class="sezione sezione-due" aria-labelledby="come">
    <div>
      <h2 id="come">{t["come_h2"]}</h2>
      <ol class="passi">{passi}</ol>
    </div>
    <div class="patti">
      <h2>{t["patti_h2"]}</h2>
      <ul>{patti}</ul>
    </div>
  </section>

  <section class="chiusura" aria-labelledby="chiudi">
    <h2 id="chiudi">{t["chiusura_h2"]}</h2>
    <p>{t["chiusura"]}</p>
    <a class="numero numero-piccolo" href="{TEL_LINK}"><span>{TELEFONO}</span></a>
    {bottoni}
  </section>
</main>
<footer class="piede">
  <p>{t["footer"]}</p>
  <p>{t["privacy"]}</p>
</footer>
</body>
</html>
'''


def main():
    for lg, t in TESTI.items():
        dest = QUI / t["percorso"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(pagina(lg), encoding="utf-8")
        print("scritto", dest.relative_to(QUI))


if __name__ == "__main__":
    main()
