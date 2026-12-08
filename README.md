# Calorie Tracker

Proiect realizat de: Militaru David-Cristian, Caruntu David-Ioan.
Proiectul prezinta o aplicatie simpla unde se pot introduce mancarea si gramajul, iar aceasta calculeaza caloriile, proteinele, carbohidratii si grasimile pe zi.
Este utila in a tine evidenta a cat consumi si de a-ti seta limite in functie de obiectivele tale.


## Functionalitate

- se introduc mancarea si gramajul, iar aplicatia arata caloriile si macronutrientii: proteine, carbo, grasimi
- intai cauta intr-o lista definita in cod (merge si local, fara internet)
- daca nu gaseste acolo, cauta pe net pe Open Food Facts
- daca nu gaseste deloc sau nu e ce trebuie, se pot introduce manual valorile la 100g
- salveaza tot ce s-a introdus in calories.json pe fiecare zi, ca sa nu se stearga cand se inchide programul
- se poate sterge o mancare din lista daca a fost introdusa gresit
- are buton pentru ultimele 7 zile si face media
- are calculator de BMI
- se poate seta un obiectiv zilnic de calorii ori manual, ori sa fie calculat automat

## Fisiere

- gui.py - acesta contine interfata
- api.py - lista locala cu alimente si partea care cauta pe Open Food Facts
- calorie_tracker.py - partea care salveaza in json si face calculele pentru BMI, total si obiectiv

## Librarii necesare

Trebuie instalat doar `requests` (pentru cautarea pe net). Restul (`tkinter`, `json`, `os`, `datetime`) sunt deja in Python.
Daca nu este instalat `requests`, programul tot merge, dar doar cu alimentele locale si introducere manuala.

## Formule

- BMI = greutate / (inaltime * inaltime)
- Necesar caloric (Mifflin-St Jeor):
  - baieti: (10 * greutate + 6.25 * inaltime_cm - 5 * varsta + 5) * activitate
  - fete: (10 * greutate + 6.25 * inaltime_cm - 5 * varsta - 161) * activitate

## Observatii

- Cand cauta pe net poate dura cateva secunde pana gaseste.
- Unelor produse de pe net nu sunt trecuti macronutrientii si atunci pune 0.
- Fisierul calories.json se creeaza singur prima data cand se adauga ceva.
