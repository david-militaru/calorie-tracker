import json
import os

FISIER = "calories.json"


def incarca():
    if not os.path.exists(FISIER):
        return {"obiectiv": None, "zile": {}}
    try:
        with open(FISIER, "r", encoding="utf-8") as f:
            d = json.load(f)
    except Exception:
        return {"obiectiv": None, "zile": {}}
    if "zile" not in d:
        zile = {}
        for zi, mese in d.items():
            lista_noua = []
            for k in mese:
                lista_noua.append({
                    "nume": "(fara nume)",
                    "grame": None,
                    "kcal": float(k),
                    "proteine": 0.0,
                    "carbo": 0.0,
                    "grasimi": 0.0,
                })
            zile[zi] = lista_noua
        d = {"obiectiv": None, "zile": zile}
    return d


def salveaza(date_app):
    with open(FISIER, "w", encoding="utf-8") as f:
        json.dump(date_app, f, indent=4, ensure_ascii=False)


def totale_zi(mese):
    kcal = 0
    prot = 0
    carb = 0
    gras = 0
    for m in mese:
        kcal = kcal + m.get("kcal", 0)
        prot = prot + m.get("proteine", 0)
        carb = carb + m.get("carbo", 0)
        gras = gras + m.get("grasimi", 0)
    return round(kcal, 1), round(prot, 1), round(carb, 1), round(gras, 1)


def calculeaza_bmi(g, h):
    if h > 3:
        h = h / 100
    bmi = g / (h ** 2)
    if bmi < 18.5:
        cat = "subponderal"
    elif bmi < 25:
        cat = "greutate normala"
    elif bmi < 30:
        cat = "supraponderal"
    else:
        cat = "obezitate"
    return round(bmi, 1), cat


def calculeaza_obiectiv(g, h, v, sex, act):
    if h < 3:
        h = h * 100
    if sex == "m":
        bmr = 10 * g + 6.25 * h - 5 * v + 5
    else:
        bmr = 10 * g + 6.25 * h - 5 * v - 161
    factori = {"1": 1.2, "2": 1.375, "3": 1.55, "4": 1.725}
    fac = factori.get(act, 1.2)
    return round(bmr * fac)