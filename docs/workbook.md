# Fallbuch · von Rohzeitpunkten zur begründeten Feststellung

Alle Fälle und Datensätze sind fiktiv und speziell für dieses Repository erstellt. Der ursprüngliche Kurs-Lernplan bleibt separat. Das Fallbuch übt die Analyse, Belegführung und Formulierung überprüfbarer Gegenmaßnahmen.

```bash
python3 -m casebook list
python3 -m casebook brief restore-drill
python3 -m casebook timeline restore-drill
python3 -m casebook trace restore-drill R7
python3 -m casebook template restore-drill > antwort.json
python3 -m casebook grade restore-drill antwort.json
```

Die Quellen besitzen unabhängige Uhren. Ein positiver Offset bedeutet, dass die Quelle vorgeht. Der Prüfer zieht den dokumentierten Versatz vom Rohzeitpunkt ab. Der Zeitstrahl behält beide Werte. Ereignis-ID und Quelle machen Einträge trotz gleicher Uhrzeit unterscheidbar. Ein Verweis dokumentiert eine in der Fallakte angegebene Beziehung. Zeitliche Nähe allein erzeugt keine Beziehung.

## Auswertungsbogen

| Abschnitt | Was in den Bericht gehört |
| --- | --- |
| Feststellung | Ein Satz zu Person, System, Zeitraum und beobachtetem Zustand |
| Belegkette | Ereignis-IDs mit Quelle und normalisiertem Zeitpunkt |
| Alternative Erklärung | Welche weitere Quelle könnte die Hypothese widerlegen? |
| Maßnahme | Eine überprüfbare Änderung mit Verantwortungsbereich und Nachtest |

Antworten vom Typ `set` werden unabhängig von ihrer Reihenfolge geprüft. Bei `sequence` zählt die genaue Reihenfolge. Eine fachlich abweichende gültige Antwort liefert einen Hinweis und Exitcode 1. Unbekannte oder doppelte IDs sind Eingabefehler mit Exitcode 2. Die Bewertungsdaten sind offen, damit eigene Fälle ergänzt und unabhängig besprochen werden können.
