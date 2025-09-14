| ID  | Név                               | Követelmény                               | Verzió | Megjegyzés                                                                              |
| --- | --------------------------------- | ----------------------------------------- | ------ | --------------------------------------------------------------------------------------- |
| 001 | Főoldal                           | A főoldal listázza a vicceket             | v0.1   | A kezdőoldal megjeleníti az adatbázisban tárolt viccek listáját, alapvető navigációval. |
| 002 | Vicc adatbázis                    | A rendszer tárolja a vicceket             | v0.1   | Adatbázis-struktúra létrehozása a szöveges viccek tárolásához (ID, szöveg, dátum).      |
| 003 | Vicc hozzáadása                   | Új vicc feltöltése a listába              | v0.2   | Felhasználó új viccet küldhet be űrlapon keresztül, ami az adatbázisba kerül.           |
| 004 | Vicc törlése                      | Meglévő vicc törlése                      | v0.2   | Felhasználó törölhet vicceket (Törlés gomb + backend törlés endpoint).                         |
| 005 | Vicc módosítása                   | Meglévő vicc szerkesztése                 | v0.2   | Bárki módosíthatja a vicc szövegét. Az adatbázis menti a változásokat (backend).               |
| 006 | Közzététel idejének megjelenítése | Vicc hozzáadásának dátuma látható         | v0.2   | Minden vicc listázásánál látszik a közzététel időbélyege.                               |
| 007 | Módosítás jelzése                 | Mutatja ha egy vicc szerkesztve lett      | v0.3   | A viccek mellett egy ikon/flag jelzi, ha a tartalom utólag szerkesztve lett.            |
| 008 | Vicc megnyitása                   | Vicc külön oldalon való megnyitása        | v0.3   | Kattintással egy vicc részletes nézetben új oldalon jelenik meg.                        |
| 009 | Vicc értékelése                   | Viccek pontozása                          | v0.4   | Felhasználók pozitív/negatív szavazatot adhatnak a viccekre.                            |
| 010 | Hozzászólások adatbázis           | Hozzászólások tárolása adatbázisban       | v0.4   | Adatmodell kialakítása hozzászólásokhoz (ID, vicc\_ID, szöveg, user\_ID, dátum).        |
| 011 | Hozzászólás írása                 | Felhasználó hozzászólhat vicchez          | v0.4   | Minden vicc részletes oldalán lehet kommentelni.                                        |
| 012 | Hozzászólás törlése               | Meglévő hozzászólás törlése               | v0.4   | Felhasználó törölheti bárki kommentjét.                                                 |
| 013 | Hozzászólás módosítása            | Meglévő hozzászólás szerkesztése          | v0.4   | Komment szövegének módosítása, a rendszer menti a változást.                            |
| 014 | Hozzászólás módosításának jelzése | Ikon mutatja ha módosítva lett            | v0.4   | Ha egy komment szerkesztve lett, a felületen látszik a "módosítva" státusz.             |
| 015 | Hozzászólás ideje                 | Hozzászólás közzététel ideje látható      | v0.4   | Minden hozzászólásnál látszik a dátum/időbélyeg.                                        |
| 016 | Hozzászólás értékelése            | Hozzászólások pontozása                   | v0.4   | Kommentek pozitív/negatív értékelése a közösség által.                                  |
| 017 | Vicc megosztása                   | Vicc megosztása más platformon            | v0.4   | Gomb a viccek közvetlen megosztására (link másolása).             |
| 018 | Rendezés pontszám alapján         | Viccek rendezése értékelés szerint        | v0.5   | Lista rendezése legmagasabbtól legalacsonyabb pontszám szerint.                         |
| 019 | Rendezés legújabb alapján         | Viccek rendezése feltöltési dátum szerint | v0.5   | Lista rendezése legújabb viccek felé.                                                   |
| 020 | Rendezés legrégebbi alapján       | Viccek rendezése régi dátum szerint       | v0.5   | Lista rendezése a legrégebben feltöltött viccektől kezdve.                              |
| 021 | Vicc típusának kiválasztása       | Szöveges vagy képes vicc feltöltése       | v0.6   | Feltöltésnél választási lehetőség: szöveg alapú vagy kép alapú vicc.                    |
| 022 | Képes vicc hozzáadása             | Kép alapú vicc feltöltése                 | v0.6   | Felhasználó képet tölthet fel, amit a rendszer viccként kezel.                          |
| 023 | Képes vicc törlése                | Kép alapú vicc törlése                    | v0.6   | Feltöltő törölheti bárki képes viccét.                                                  |
| 024 | Képes vicc módosítása             | Kép alapú vicc szerkesztése               | v0.6   | Kép alapú vicc leírása szerkeszthető.                                                   |
| 025 | Viccek kategorizálása             | Viccek kategóriákba sorolása              | v0.7   | Feltöltésnél megadható vicc kategória (pl. állatos, politikai, geek).                   |
| 026 | Szűrés kategóriák alapján         | Viccek szűrése kategóriák szerint         | v0.7   | Felhasználó csak adott kategóriába tartozó vicceket láthat.                             |
| 027 | Véletlen vicc                     | Random vicc megjelenítése gombnyomásra    | v0.7   | Egy gombbal véletlenszerű viccet jelenít meg az adatbázisból.                           |
| 028 | Főoldal formázása                 | A főoldal UI javítása                     | v0.8   | A dizájn letisztultabbá tétele, elemek egységes stílusban.                              |
| 029 | Sötét mód                         | Dark mode beállítása                      | v0.8   | Felhasználó átválthat világos és sötét megjelenítés között.                             |
| 030 | Reszponzivitás                    | Mobil- és tableteszközök támogatása       | v1.0   | A webapp teljesen reszponzív, minden képernyőméreten jól használható.                   |