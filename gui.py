from datetime import date, timedelta
import tkinter as tk
from tkinter import messagebox, simpledialog
import api
import calorie_tracker


def refresh():
    azi = str(date.today())
    mese = date_app["zile"].get(azi, [])
    lista.delete(0, tk.END)
    nr = 1
    for m in mese:
        if m.get("grame"):
            g = f"{m['grame']}g"
        else:
            g = "-"
        p = m.get("proteine", 0)
        c = m.get("carbo", 0)
        gr = m.get("grasimi", 0)
        lista.insert(
            tk.END,
            f"{nr}. {m['nume']} ({g}) - {m['kcal']} kcal | P:{p}g C:{c}g G:{gr}g"
        )
        nr = nr + 1

    tot, prot, carb, gras = calorie_tracker.totale_zi(mese)
    lbl_total.config(text=f"Total azi: {tot} kcal")
    lbl_macro.config(text=f"Proteine: {prot}g   |   Carbo: {carb}g   |   Grasimi: {gras}g")

    ob = date_app.get("obiectiv")
    if ob:
        ramas = round(ob - tot, 1)
        if ramas >= 0:
            lbl_ob.config(text=f"Obiectiv: {ob} kcal / {ramas} kcal", fg="darkgreen")
        else:
            lbl_ob.config(text=f"Obiectiv: {ob} kcal (depasit cu {-ramas} kcal)", fg="red")
    else:
        lbl_ob.config(text="Obiectiv: nesetat", fg="gray")


def cere_numar_dialog(titlu, mesaj, maxim, implicit=""):
    txt = simpledialog.askstring(titlu, mesaj, initialvalue=implicit)
    if txt is None:
        return None
    try:
        val = float(txt.strip().replace(",", "."))
        if val < 0 or val > maxim:
            raise ValueError
        return val
    except ValueError:
        messagebox.showerror("Eroare", "Valoare invalida!")
        return "err"


def adauga():
    nume = e_nume.get().strip()
    if not nume:
        messagebox.showwarning("Atentie", "Scrie ce ai mancat!")
        return

    try:
        grame = float(e_grame.get().strip().replace(",", "."))
        if grame <= 0 or grame > 5000:
            raise ValueError
    except ValueError:
        messagebox.showwarning("Atentie", "Introdu grame valide (1 - 5000)!")
        return

    nume_final = nume
    vals = None

    rez = api.cauta_local(nume)
    if rez:
        a, v = rez
        msg = f"Gasit local: {a}\n{v[0]} kcal | P:{v[1]}g C:{v[2]}g G:{v[3]}g (la 100g).\nFolosesc?"
        if messagebox.askyesno("Gasit local", msg):
            nume_final, vals = a, v

    if vals is None:
        lbl_status.config(text="Caut online...")
        fereastra.update()
        rez = api.cauta_online(nume)
        lbl_status.config(text="")
        if rez:
            a, v = rez
            msg = f"Gasit online: {a}\n{v[0]} kcal | P:{v[1]}g C:{v[2]}g G:{v[3]}g (la 100g).\nFolosesc?"
            if messagebox.askyesno("Gasit online", msg):
                nume_final, vals = a, v

    if vals is None:
        k = cere_numar_dialog("Manual", f"Nu am gasit '{nume}'.\nKcal la 100g:", 1000)
        if k is None or k == "err":
            return
        p = cere_numar_dialog("Manual", "Proteine la 100g (g):", 100, "0")
        if p is None or p == "err":
            return
        c = cere_numar_dialog("Manual", "Carbohidrati la 100g (g):", 100, "0")
        if c is None or c == "err":
            return
        g = cere_numar_dialog("Manual", "Grasimi la 100g (g):", 100, "0")
        if g is None or g == "err":
            return
        vals = (k, p, c, g)

    kcal = round(vals[0] * grame / 100, 1)
    prot = round(vals[1] * grame / 100, 1)
    carb = round(vals[2] * grame / 100, 1)
    gras = round(vals[3] * grame / 100, 1)

    azi = str(date.today())
    if azi not in date_app["zile"]:
        date_app["zile"][azi] = []

    date_app["zile"][azi].append({
        "nume": nume_final,
        "grame": grame,
        "kcal": kcal,
        "proteine": prot,
        "carbo": carb,
        "grasimi": gras,
    })
    calorie_tracker.salveaza(date_app)

    e_nume.delete(0, tk.END)
    e_grame.delete(0, tk.END)
    lbl_status.config(text=f"Adaugat: {nume_final} = {kcal} kcal (P:{prot}g C:{carb}g G:{gras}g)")
    refresh()


def sterge():
    sel = lista.curselection()
    if not sel:
        messagebox.showinfo("Info", "Selecteaza o mancare din lista ca sa o stergi.")
        return
    azi = str(date.today())
    mese = date_app["zile"].get(azi, [])
    mese.pop(sel[0])
    calorie_tracker.salveaza(date_app)
    refresh()


def fereastra_7zile():
    w = tk.Toplevel(fereastra)
    w.title("Ultimele 7 zile")
    w.geometry("480x280")
    w.config(bg="#e8f5e9")

    tk.Label(w, text="Rezumat ultimele 7 zile", font=("Arial", 12, "bold"), bg="#e8f5e9", fg="darkgreen").pack(pady=8)

    azi = date.today()
    totaluri = []
    linii = []
    for i in range(6, -1, -1):
        zi = str(azi - timedelta(days=i))
        mese = date_app["zile"].get(zi, [])
        tot, prot, carb, gras = calorie_tracker.totale_zi(mese)
        if mese:
            totaluri.append(tot)
        linii.append(f"{zi} : {tot} kcal | P:{prot}g C:{carb}g G:{gras}g")

    box = tk.Label(w, text="\n".join(linii), justify="left", font=("Courier", 9), bg="white", relief="solid", bd=1, padx=10, pady=8)
    box.pack(pady=5)

    if totaluri:
        med = round(sum(totaluri) / len(totaluri))
        tk.Label(w, text=f"Media: {med} kcal / zi", font=("Arial", 10, "bold"), bg="#e8f5e9").pack(pady=6)

    tk.Button(w, text="Inchide", bg="lightgreen", command=w.destroy).pack(pady=4)


def fereastra_bmi():
    w = tk.Toplevel(fereastra)
    w.title("Calculator BMI")
    w.geometry("300x220")
    w.config(bg="#e8f5e9")

    tk.Label(w, text="Greutate (kg):", bg="#e8f5e9").pack(pady=(12, 2))
    eg = tk.Entry(w, bg="white")
    eg.pack()

    tk.Label(w, text="Inaltime (cm sau m):", bg="#e8f5e9").pack(pady=(8, 2))
    eh = tk.Entry(w, bg="white")
    eh.pack()

    rez_lbl = tk.Label(w, text="", font=("Arial", 11, "bold"), bg="#e8f5e9")
    rez_lbl.pack(pady=10)

    def calc():
        try:
            g = float(eg.get().strip().replace(",", "."))
            h = float(eh.get().strip().replace(",", "."))
             if g <= 0 or g> 400 or h <= 0 or h>300:
                raise ValueError
        except ValueError:
            rez_lbl.config(text="Date invalide!", fg="red")
            return
        bmi, cat = calorie_tracker.calculeaza_bmi(g, h)
        rez_lbl.config(text=f"BMI: {bmi} ({cat})", fg="darkgreen")

    tk.Button(w, text="Calculeaza", bg="#4caf50", fg="white", command=calc).pack()


def fereastra_obiectiv():
    w = tk.Toplevel(fereastra)
    w.title("Obiectiv zilnic")
    w.geometry("330x360")
    w.config(bg="#e8f5e9")

    tk.Label(w, text="Seteaza manual (kcal/zi):", font=("Arial", 10, "bold"), bg="#e8f5e9").pack(pady=(10, 2))
    e_man = tk.Entry(w, bg="white")
    e_man.pack()

    def salv_manual():
        try:
            ob = round(float(e_man.get().strip().replace(",", ".")))
            if ob <= 0 or ob > 10000:
                raise ValueError
        except ValueError:
            messagebox.showerror("Eroare", "Introdu un numar valid!")
            return
        date_app["obiectiv"] = ob
        calorie_tracker.salveaza(date_app)
        refresh()
        w.destroy()

    tk.Button(w, text="Salveaza manual", bg="#4caf50", fg="white", command=salv_manual).pack(pady=6)

    tk.Label(w, text="--- sau estimeaza automat ---", bg="#e8f5e9", fg="gray").pack(pady=6)

    f = tk.Frame(w, bg="#e8f5e9")
    f.pack()

    tk.Label(f, text="Greutate (kg):", bg="#e8f5e9").grid(row=0, column=0, sticky="e", pady=2)
    e_g = tk.Entry(f, width=12, bg="white")
    e_g.grid(row=0, column=1, padx=5)

    tk.Label(f, text="Inaltime (cm):", bg="#e8f5e9").grid(row=1, column=0, sticky="e", pady=2)
    e_h = tk.Entry(f, width=12, bg="white")
    e_h.grid(row=1, column=1, padx=5)

    tk.Label(f, text="Varsta:", bg="#e8f5e9").grid(row=2, column=0, sticky="e", pady=2)
    e_v = tk.Entry(f, width=12, bg="white")
    e_v.grid(row=2, column=1, padx=5)

    tk.Label(f, text="Sex (m/f):", bg="#e8f5e9").grid(row=3, column=0, sticky="e", pady=2)
    e_s = tk.Entry(f, width=12, bg="white")
    e_s.insert(0, "m")
    e_s.grid(row=3, column=1, padx=5)

    tk.Label(f, text="Activitate (1-4):", bg="#e8f5e9").grid(row=4, column=0, sticky="e", pady=2)
    e_a = tk.Entry(f, width=12, bg="white")
    e_a.insert(0, "3")
    e_a.grid(row=4, column=1, padx=5)

    tk.Label(w, text="1=sedentar, 2=usoara, 3=moderata, 4=intensa", font=("Arial", 8), bg="#e8f5e9").pack(pady=4)

    def estimeaza():
        try:
            g = float(e_g.get().strip().replace(",", "."))
            h = float(e_h.get().strip().replace(",", "."))
            v = float(e_v.get().strip().replace(",", "."))
            if g <= 0 or h <= 0 or v <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Eroare", "Date invalide!")
            return
        ob = calorie_tracker.calculeaza_obiectiv(g, h, v, e_s.get().strip().lower(), e_a.get().strip())
        date_app["obiectiv"] = ob
        calorie_tracker.salveaza(date_app)
        refresh()
        messagebox.showinfo("Obiectiv", f"Obiectiv estimat si salvat: {ob} kcal/zi")
        w.destroy()

    tk.Button(w, text="Estimeaza si salveaza", bg="lightgreen", command=estimeaza).pack(pady=8)


date_app = calorie_tracker.incarca()

fereastra = tk.Tk()
fereastra.title("Calorie Tracker")
fereastra.geometry("580x550")
fereastra.config(bg="#e8f5e9")

tk.Label(fereastra, text="Calorie Tracker", font=("Arial", 16, "bold"), bg="#e8f5e9", fg="darkgreen").pack(pady=(10, 2))

lbl_total = tk.Label(fereastra, text="Total azi: 0 kcal", font=("Arial", 12, "bold"), bg="#e8f5e9")
lbl_total.pack()

lbl_macro = tk.Label(fereastra, text="Proteine: 0g   |   Carbo: 0g   |   Grasimi: 0g", font=("Arial", 10), bg="#e8f5e9", fg="#2e7d32")
lbl_macro.pack(pady=2)

lbl_ob = tk.Label(fereastra, text="", font=("Arial", 10), bg="#e8f5e9")
lbl_ob.pack(pady=(0, 8))

zona_add = tk.Frame(fereastra, bg="white", bd=1, relief="solid", padx=10, pady=8)
zona_add.pack(fill="x", padx=15, pady=4)

tk.Label(zona_add, text="Mancare:", bg="white").grid(row=0, column=0, sticky="w")
e_nume = tk.Entry(zona_add, width=30, bg="#f9fff9")
e_nume.grid(row=0, column=1, padx=6, pady=3)

tk.Label(zona_add, text="Grame:", bg="white").grid(row=1, column=0, sticky="w")
e_grame = tk.Entry(zona_add, width=10, bg="#f9fff9")
e_grame.grid(row=1, column=1, sticky="w", padx=6, pady=3)

tk.Button(zona_add, text="Adauga", width=12, bg="#4caf50", fg="white", command=adauga).grid(row=0, column=2, rowspan=2, padx=10)

lbl_status = tk.Label(fereastra, text="", font=("Arial", 9), bg="#e8f5e9", fg="darkgreen")
lbl_status.pack(pady=3)

tk.Label(fereastra, text="Ce ai mancat azi:", bg="#e8f5e9", anchor="w").pack(fill="x", padx=18)

lista = tk.Listbox(fereastra, width=65, height=11, bg="white", font=("Arial", 10))
lista.pack(padx=15, pady=4, fill="both", expand=True)

tk.Button(fereastra, text="Sterge selectat", bg="#ef5350", fg="white", command=sterge).pack(pady=4)

zona_jos = tk.Frame(fereastra, bg="#e8f5e9")
zona_jos.pack(pady=10)

tk.Button(zona_jos, text="Ultimele 7 zile", width=15, bg="#a5d6a7", command=fereastra_7zile).pack(side="left", padx=5)
tk.Button(zona_jos, text="Calculeaza BMI", width=15, bg="#a5d6a7", command=fereastra_bmi).pack(side="left", padx=5)
tk.Button(zona_jos, text="Obiectiv zilnic", width=15, bg="#a5d6a7", command=fereastra_obiectiv).pack(side="left", padx=5)

refresh()
fereastra.mainloop()
