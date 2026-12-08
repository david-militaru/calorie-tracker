try:
    import requests
except ImportError:
    requests = None

HEADERS = {"User-Agent": "CalorieTracker-ProiectScoala/1.0"}

ALIMENTE = {
    "mar": (52, 0.3, 14, 0.2),
    "banana": (89, 1.1, 23, 0.3),
    "portocala": (47, 0.9, 12, 0.1),
    "ou": (155, 13, 1.1, 11),
    "paine alba": (265, 9, 49, 3.2),
    "paine integrala": (247, 13, 41, 3.4),
    "orez fiert": (130, 2.7, 28, 0.3),
    "paste fierte": (131, 5, 25, 1.1),
    "cartofi fierti": (87, 1.9, 20, 0.1),
    "cartofi prajiti": (312, 3.4, 41, 15),
    "piept de pui": (165, 31, 0, 3.6),
    "carne de porc": (242, 27, 0, 14),
    "carne de vita": (250, 26, 0, 15),
    "somon": (208, 20, 0, 13),
    "ton conserva": (116, 26, 0, 1),
    "lapte": (61, 3.2, 4.8, 3.3),
    "iaurt": (61, 3.5, 4.7, 3.3),
    "branza telemea": (264, 17, 1, 21),
    "cascaval": (360, 25, 1.5, 28),
    "unt": (717, 0.9, 0.1, 81),
    "ulei": (884, 0, 0, 100),
    "zahar": (387, 0, 100, 0),
    "ciocolata": (546, 5, 61, 31),
    "rosii": (18, 0.9, 3.9, 0.2),
    "castraveti": (15, 0.7, 3.6, 0.1),
    "morcov": (41, 0.9, 10, 0.2),
    "fasole fiarta": (127, 8.7, 23, 0.5),
    "mamaliga": (85, 2, 18, 0.4),
}


def curata(text):
    text = text.strip().lower()
    inlocuiri = {
        "ă": "a", "â": "a", "î": "i",
        "ș": "s", "ş": "s", "ț": "t", "ţ": "t",
    }
    for veche, noua in inlocuiri.items():
        text = text.replace(veche, noua)
    return text


def cauta_local(nume):
    cheie = curata(nume)
    if cheie in ALIMENTE:
        return cheie, ALIMENTE[cheie]
    for a, vals in ALIMENTE.items():
        if cheie in a or a in cheie:
            return a, vals
    return None


def ia_nr(nutr, chei):
    for c in chei:
        if c in nutr and nutr[c] is not None and nutr[c] != "":
            try:
                return round(float(nutr[c]), 1)
            except Exception:
                pass
    return None


def ia_valori(p):
    nutr = p.get("nutriments")
    if not nutr:
        return None
    kcal = ia_nr(nutr, ("energy-kcal_100g", "energy-kcal"))
    if kcal is None:
        kj = ia_nr(nutr, ("energy_100g",))
        if kj is not None:
            kcal = round(kj / 4.184, 1)
    if kcal is None:
        return None
    prot = ia_nr(nutr, ("proteins_100g", "proteins"))
    carb = ia_nr(nutr, ("carbohydrates_100g", "carbohydrates"))
    gras = ia_nr(nutr, ("fat_100g", "fat"))
    if prot is None:
        prot = 0.0
    if carb is None:
        carb = 0.0
    if gras is None:
        gras = 0.0
    return kcal, prot, carb, gras


def cauta_online(nume):
    if requests is None:
        return None
    surse = [
        ("https://search.openfoodfacts.org/search",
         {"q": nume, "page_size": 15, "langs": "ro,en"}, "hits"),
        ("https://world.openfoodfacts.org/cgi/search.pl",
         {"search_terms": nume, "search_simple": 1, "action": "process",
          "json": 1, "page_size": 15}, "products"),
    ]
    for url, params, cheie in surse:
        produse = []
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=15)
            if r.status_code == 200:
                produse = r.json().get(cheie, [])
        except Exception:
            produse = []
        for p in produse:
            vals = ia_valori(p)
            if vals:
                nume_prod = p.get("product_name")
                if not nume_prod:
                    nume_prod = nume
                return nume_prod, vals
    return None