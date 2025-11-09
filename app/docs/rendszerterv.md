# Usecase ábra
![](../static/img/usecase_abra.png)

# User stories
1. János bácsi megnyitja a viccportált, hogy kikapcsolódjon a nap végén. Böngészi a vicceket, kiválasztja a neki tetszőket, és jegyzeteli a legjobbakat, hogy este meg tudja nevettetni a családját.

**Taskok:**  
- Backend: viccek lekérése az adatbázisból  
- Backend: rendezés pontszám/dátum/kategória szerint  
- Frontend: lista megjelenítése főoldalon  
- Frontend: kattintásos kiválasztás és jegyzet mentése  
- Teszt: ellenőrizni, hogy a lista helyesen jelenik meg minden szűrés/rendezés esetén  

2. Julcsi rákattint a „véletlen vicc” gombra, hogy új, ismeretlen poénokkal találkozzon. A megjelenő vicc annyira abszurd, hogy hangosan felnevet, majd a legjobb viccet megosztja a barátaival, hogy ők is nevethessenek.

**Taskok:**  
- Backend: véletlenszerű vicc lekérése  
- Frontend: véletlen vicc megjelenítése modálban vagy külön dobozban  
- Frontend: „megosztás” gomb implementálása  
- Teszt: véletlen vicc mindig megjelenik, és a megosztás működik  

3. Gábor szűrni szeretné a vicceket „állatos” kategóriára, hogy gyorsan megtalálja a kedvenc témáját. Rendezés után kiválasztja a legviccesebb állatos viccet, és elmenti későbbre, hogy a barátaival megoszthassa.

**Taskok:**  
- Backend: szűrés kategória alapján  
- Backend: rendezés pontszám szerint  
- Frontend: szűrő és rendező gombok implementálása  
- Frontend: kiválasztott vicc mentése későbbre  
- Teszt: szűrés és mentés helyesen működik  

4. Mária minden viccet értékel a portálon, hogy a rendszer tudja, melyik poén a legnépszerűbb. A legviccesebb viccnél hangosan nevet, majd pontozza, így segít más felhasználóknak a kiválasztásban.

**Taskok:**  
- Frontend: pontozó UI implementálása  
- Backend: pontozás mentése adatbázisba  
- Frontend: pontszám visszajelzés a felhasználónak  
- Teszt: pontszám mentése és helyes megjelenítése  

5. Laci megosztja a kedvenc vicceket barátaival a portál „megosztás” funkciójával, hogy a közösség együtt nevethessen. A megosztás után elégedetten folytatja a böngészést, és felfrissül a viccek által.

**Taskok:**  
- Frontend: „megosztás” gomb implementálása  
- Backend: megosztás link generálása  
- Frontend: link küldése barátoknak (pl. copy vagy social share)  
- Teszt: link működik és a megosztott vicc megjelenik  

6. Anna új viccet hoz létre a munkahelyi stresszről, hogy a közösség szórakozhasson. Feltölti a portálra, látja az első lájkokat, és örömmel reagál a visszajelzésekre, ami motiválja a következő vicc elkészítésére.

**Taskok:**  
- Frontend: vicc feltöltési űrlap implementálása  
- Backend: új vicc mentése adatbázisba  
- Frontend: visszajelzés a sikeres feltöltésről  
- Teszt: új vicc valóban megjelenik a listában  

7. Péter meglévő viccét módosítja, hogy még viccesebb legyen a közösség számára. Hozzáad egy humoros elemet, majd elmenti az új verziót, így a portálon a legfrissebb, legszórakoztatóbb vicc jelenik meg.

**Taskok:**  
- Frontend: szerkesztő UI implementálása  
- Backend: vicc módosítása az adatbázisban  
- Frontend: frissített vicc megjelenítése  
- Teszt: módosítás mentése és helyes visszaadás

8. Zsófi hozzászólást ír egy vicchez, hogy elmondja a véleményét és más felhasználókkal interakcióba lépjen. A kommentje hasznos és vicces, így hozzájárul a közösség aktivitásához.

**Taskok:**  
- Frontend: hozzászólás űrlap implementálása  
- Backend: hozzászólás mentése  
- Frontend: hozzászólás megjelenítése a vicc alatt  
- Teszt: hozzászólás mentése és megjelenítése  

9. Tamás minden hozzászólást értékel, hogy a portál kiemelje a legjobb kommenteket. A pozitív visszajelzésekkel motiválja a többieket, és segít, hogy a legviccesebb kommentek könnyen megtalálhatók legyenek.

**Taskok:**  
- Frontend: pontozó gomb implementálása a kommentekhez  
- Backend: pontozás mentése adatbázisban  
- Frontend: pontszám frissítése a UI-ban  
- Teszt: pontozás mentése helyesen  

10. Éva módosítja a saját hozzászólását, hogy pontosabban fejezze ki a véleményét és növelje a humorhatást. A módosítás után elégedetten látja, hogy a komment jobban illeszkedik a vicchez.

**Taskok:**  
- Frontend: komment szerkesztő UI  
- Backend: komment módosítása  
- Frontend: frissített komment megjelenítése  
- Teszt: módosítás mentése és helyes visszaadás  

11. Andris hibás kommentjét törli, hogy a portál tartalma tiszta és érthető maradjon. A gyors intézkedésével segít a közösségnek, hogy a fontos kommentek jobban kiemelkedjenek.

**Taskok:**  
- Frontend: törlés gomb implementálása  
- Backend: komment törlése az adatbázisból  
- Frontend: komment eltávolítása a felületről  
- Teszt: törölt komment nem jelenik meg  

12. János bácsi újra böngészi a vicceket, mert szeretné felfedezni a legújabb poénokat. Kiválasztja a legviccesebbeket, és megjegyzi őket, hogy a családjával is megoszthassa.

13. Julcsi rányom a „véletlen vicc” gombra, hogy mindig új humorforrást találjon. A vicc elolvasása után megosztja a legjobb részt barátaival, így növelve a közösségi élményt.

14. Gábor újra szűr „politikai” viccekre, hogy gyorsan megtalálja a témájához illő poénokat. Kiválasztja a legviccesebbet, és elmenti, hogy később könnyen visszatérhessen hozzá.

15. Mária tovább pontozza a vicceket, hogy a legnépszerűbb poénok előrébb kerüljenek. Egy rossz vicc ellenére hangosan nevet, és pontozza, így segít a közösségnek a kiválasztásban.

16. Laci új viccet oszt meg, hogy a barátai is nevethessenek. A megosztás után folytatja a böngészést, így élvezetessé téve a portál használatát.

17. Anna új viccet készít a munkahelyi koffeinhiányról, és feltölti a portálra. A lájkok növekedése motiválja, hogy a következő viccet még viccesebbre készítse.

18. Péter módosítja a viccét, hozzáad egy beszélő banánt, hogy még szórakoztatóbb legyen. Az új vicc azonnal népszerűvé válik, és a közösség nagyra értékeli a kreativitását.

19. Zsófi új hozzászólást ír, hogy reagáljon a viccre. A kommentje humoros és releváns, így növeli a közösség interakcióját.

20. Tamás minden kommentet értékel, hogy kiemelje a legjobb reakciókat. A pozitív visszajelzés motiválja a többieket, és élénkíti a portál közösségét.

21. Éva módosítja a kommentjét, hogy pontosabb legyen és jobban illeszkedjen a vicchez. A változtatás után elégedett, hogy a hozzászólása relevánsabbá vált.

22. Andris törli a hibás kommentjét, hogy a portál tartalma rendezett maradjon. A közösség könnyebben olvashatja a releváns kommenteket, így mindenki jobban élvezheti a vicceket.

# Class diagram
![](../static/img/class_diagram.png)

# Adatbázis terv
![](../static/img/adatbazis_terv.png)