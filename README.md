# Farids Lernseite

Eine Lernseite für alle Fächer und Klausuren. Aktuell ist LF6 fertig. LF1 bis LF5 und die AP1 sind als Platzhalter angelegt und kommen noch.

## Aufbau

1. `index.html` ist die ganze App. Die App braucht keinen Build Schritt.
2. `data/modules.js` ist das Verzeichnis aller Fächer.
3. `data/lf6.js` enthält die Daten für LF6: Fragenbank, Quiz, Abkürzungen, Lückentext und Probeklausuren.
4. `modules/lf6/pdf/` enthält die 9 Arbeitsblätter als PDF.
5. `tools/parse_lf6.py` erzeugt `data/lf6.js` neu aus den Markdown Quellen in `~/workspace/your_files/lf6-klausur/`.

Der Fortschritt wird pro Fach getrennt im Browser gespeichert. Es gibt kein Konto und kein Backend.

## Mein Zeitplan

Jedes aktive Fach hat den Bereich „Mein Zeitplan“. Es gibt keinen festen Lernplan auf der Seite. Jede Person erstellt ihren eigenen Plan in drei Schritten:

1. Startdatum wählen.
2. Zieldatum wählen, zum Beispiel den Klausurtag. Voreingestellt ist der Klausurtermin des Fachs, falls eingetragen (`examDate` in `data/modules.js`).
3. Wochentage auswählen und pro Tag die freien Minuten eintragen.

Die Seite verteilt dann den Stoff des Fachs auf die freien Tage: Arbeitsblätter lesen, Fragenbank, Quiz, Abkürzungen, Lückentext und Probeklausuren. Die letzten ein bis zwei Tage vor dem Ziel sind für Probeklausuren und Wiederholungen reserviert. Reicht die Zeit nicht für alles, sagt die Seite das klar und priorisiert: Fragenbank, Quiz, Abkürzungen, Probeklausur 1. Ist viel Zeit übrig, kommen Wiederholungsrunden dazu. Eingaben, Plan und abgehakte Aufgaben werden pro Fach im Browser gespeichert. Ein neues Fach bekommt den Zeitplan automatisch, sobald es Daten hat.

## Neues Fach hinzufügen

So fügst du ein neues Fach hinzu, zum Beispiel LF5:

1. Lege eine neue Datendatei an: `data/lf5.js`.
2. Die Datendatei registriert ihre Daten so: `window.MODULE_DATA["lf5"] = { fragenbank: [...], quiz: [...], abbrev: [...], cloze: [...], probes: [...] };`
3. Jeder Bereich ist optional. Fehlt ein Bereich in den Daten, zeigt die Seite den Bereich nicht an.
4. Öffne `data/modules.js` und ändere beim Fach LF5 den Status von `kommt noch` auf `aktiv`.
5. Trage in `data/modules.js` beim Fach die Themen, den Klausurtermin und die Arbeitsblätter ein.
6. Lege die PDFs in `modules/lf5/pdf/` ab. Die Dateinamen müssen zu den Einträgen in `data/modules.js` passen.
7. Füge in `index.html` eine Zeile für die neue Datendatei ein: `<script src="data/lf5.js"></script>`

Fertig. Navigation, Fortschritt und alle Bereiche funktionieren dann automatisch für das neue Fach.

## Daten neu erzeugen

Nach Änderungen an den LF6 Markdown Quellen:

```bash
python3 tools/parse_lf6.py
```

Das Skript prüft die Zählungen: 90 Fragenbank Fragen, 36 Quizfragen, 43 Abkürzungen, 92 Lücken, 3 Probeklausuren mit je 4 Aufgaben.

## GitHub Pages Plan, noch nicht ausgeführt

1. Repo Name: `lernseite` unter dem Account itachisenpaisama.
2. Adresse danach: https://itachisenpaisama.github.io/lernseite/
3. Inhalt des Repos: `index.html`, `data/`, `modules/`, `README.md`. Zusammen unter 2 MB.
4. GitHub Pages auf den Branch main und den Root Ordner einstellen.
5. Wichtig: Alles im Repo ist öffentlich sichtbar. Auch alle Fragen, Lösungen und Musterlösungen.
6. Erst nach Farids Freigabe der Vorschau pushen.
Live: https://itachisenpaisama.github.io/lernseite/
