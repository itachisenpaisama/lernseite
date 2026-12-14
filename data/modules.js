// Modulverzeichnis der Lernseite.
// Neues Fach hinzufügen: Eintrag hier ergänzen und eine Datendatei in data/ ablegen.
// Die Datendatei registriert sich mit window.MODULE_DATA["modul-id"] = { ... }.
window.MODULE_DATA = window.MODULE_DATA || {};
window.MODULES = [
  {
    id: "lf1", title: "LF1", subtitle: "Das Unternehmen und die eigene Rolle im Betrieb beschreiben",
    status: "kommt noch", exam: "", topics: []
  },
  {
    id: "lf2", title: "LF2", subtitle: "Arbeitsplätze nach Kundenwunsch ausstatten",
    status: "kommt noch", exam: "", topics: []
  },
  {
    id: "lf3", title: "LF3", subtitle: "Clients in Netzwerke einbinden",
    status: "kommt noch", exam: "", topics: []
  },
  {
    id: "lf4", title: "LF4", subtitle: "Schutzbedarfsanalyse im eigenen Arbeitsbereich durchführen",
    status: "kommt noch", exam: "", topics: []
  },
  {
    id: "lf5", title: "LF5", subtitle: "Software zur Verwaltung von Daten anpassen",
    status: "kommt noch", exam: "", topics: []
  },
  {
    id: "lf6", title: "LF6", subtitle: "Serviceanfragen bearbeiten",
    status: "aktiv",
    exam: "Klausur am Donnerstag, 17. Dezember 2026, bei Frau Muzenhardt.",
    examInfo: "Das Zeitfenster dauert 90 Minuten. Der Inhalt ist für 45 bis 60 Minuten ausgelegt.",
    examDate: "2026-12-17",
    topics: ["IT Lebenszyklus mit IMAC/R/D", "Dienstleistungsarten", "Dienstleistungsmanagement",
             "ITSM Prozess und Schaubild erklären", "SLAs und KPIs"],
    note: "Das Schaubild musst du nicht auswendig nachzeichnen. Du musst jede Box, jeden Pfeil und den Weg einer Meldung erklären können.",
    sheets: [
      ["LF6-01-Lernplan.pdf", "01 Lernplan", 6, "Der Plan für Sonntag bis Mittwoch Abend. Dazu der Abkürzungsdrill und die Regeln für den Klausurtag."],
      ["LF6-02-Lernskript.pdf", "02 Lernskript", 48, "Der komplette Stoff. Themen: Lebenszyklus, Dienstleistungsarten und Management, ITSM, SLA und KPI."],
      ["LF6-03-Auswendiglernblatt.pdf", "03 Auswendiglernblatt", 10, "92 Lückentexte zum Ausfüllen. Die Lösungen stehen getrennt. Den Lückentext gibt es hier auch interaktiv."],
      ["LF6-04-Abkuerzungen.pdf", "04 Abkürzungen", 14, "43 Abkürzungen mit Eselsbrücken. Erst abrufen, dann Lösungen prüfen. Dazu ein Schnelldrill auf Zeit."],
      ["LF6-05-Korrektur-Unterrichtsunterlagen.pdf", "05 Korrektur Unterrichtsunterlagen", 21, "Das echte Schaubild in drei Bändern, Schritt für Schritt erklärt. Dazu Methoden und Monitoring aus dem Unterricht."],
      ["LF6-06-Ergaenzung-meineabs.pdf", "06 Ergänzung meineabs", 60, "Lücken aus Kapitel 9 bis 11 und der KPI Fall mit Rechnung. Dazu 22 Zusatzfragen."],
      ["LF6-07-Fragenbank.pdf", "07 Fragenbank", 38, "90 Fragen als Blatt. Die Antworten stehen getrennt in Teil 2. Hier interaktiv übst du 100 Fragen, mit 10 neuen Fragen aus der Altklausur Auswertung."],
      ["LF6-08-Quiz-Fragen.pdf", "08 Quiz Fragen", 14, "Die 36 Quizfragen als Blatt. Interaktiv übst du sie im Quiz Bereich."],
      ["LF6-09-Probeklausuren.pdf", "09 Probeklausuren", 35, "3 Klausuren mit je 40 Punkten. Die Musterlösungen stehen getrennt am Ende. Interaktiv mit Timer im Probeklausuren Bereich."],
      ["LF6-10-Altklausur-Muzenhardt-Original.pdf", "10 Altklausur Muzenhardt Original", 3, "Die echte Lernkontrolle vom 11. Dezember 2024 mit 40 Punkten. Schaue dir zuerst die Aufgaben und die Punkteverteilung an."],
      ["LF6-11-Altklausur-Auswertung.pdf", "11 Altklausur Auswertung mit Musterlösungen", 26, "Musterlösung zu jeder Aufgabe der Altklausur. Dazu Fehleranalyse, Checkliste für Donnerstag und 10 neue Übungsfragen mit Lösungen."]
    ]
  },
  {
    id: "ap1", title: "AP1", subtitle: "Abschlussprüfung Teil 1, Lernfelder 1 bis 6",
    status: "kommt noch", exam: "Prüfung im Frühjahr 2027.", topics: []
  }
];
