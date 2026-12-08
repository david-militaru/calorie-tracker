# Calorie Tracker

Proiect in Python facut cu tkinter de Militaru David-Cristian si Caruntu David. E o aplicatie simpla unde bagi ce mananci si cate grame si iti calculeaza caloriile, proteinele, carbohidratii si grasimile pe zi.

## Ce face

- bagi mancarea si gramele si iti arata caloriile si macro (proteine, carbo, grasimi)
- intai cauta intr-o lista facuta de noi in cod (merge si fara net)
- daca nu gaseste acolo, cauta pe net pe Open Food Facts
- daca nu gaseste deloc sau nu e ce trebuie, poti sa bagi tu de mana valorile la 100g
- salveaza tot ce ai mancat in calories.json pe fiecare zi, ca sa nu se stearga cand inchizi programul
- poti sa stergi o mancare din lista daca ai bagat gresit
- are buton pentru ultimele 7 zile si face media
- are calculator de BMI
- poti sa iti pui un obiectiv zilnic de calorii ori manual, ori sa ti-l calculeze el

## Fisiere

- gui.py - aici e interfata (pe asta il pornesti)
- api.py - lista locala cu alimente si partea care cauta pe Open Food Facts
- logica.py - partea care salveaza in json si face calculele pentru BMI, total si obiectiv

## Librarii necesare

Trebuie instalat doar `requests` (pentru cautarea pe net). Restul (`tkinter`, `json`, `os`, `datetime`) sunt deja in Python.

Daca nu ai `requests`, programul tot merge dar doar cu alimentele locale si bagat de mana.

## Formule

- BMI = greutate / (inaltime * inaltime)
- Necesar caloric (Mifflin-St Jeor):
  - baieti: (10 * greutate + 6.25 * inaltime_cm - 5 * varsta + 5) * activitate
  - fete: (10 * greutate + 6.25 * inaltime_cm - 5 * varsta - 161) * activitate

## Observatii

- Cand cauta pe net poate sa stea cateva secunde pana gaseste, nu s-a blocat.
- La unele produse de pe net nu au trecuti macronutrientii si atunci pune 0.
- Fisierul calories.json se face singur prima data cand adaugi ceva.
