# Fallakte 01 · Zugriffsprüfung nach einem Teamwechsel

Eine fiktive Mitarbeiterin wechselt um 09:00 UTC aus dem Support ins Design. Das Ticket CH-17 gibt diesen Zeitpunkt verbindlich vor. Die neue Rolle darf das Wiki lesen. Auf die Support-Queue darf sie ab 09:00 nicht mehr zugreifen. Der Audit-Export umfasst nur ausgewählte Ereignisse.

| Datei | Inhalt |
| --- | --- |
| [events.csv](events.csv) | Zeit, Ereignis-ID, Benutzer, Ressource, Entscheidung und beobachtete Rolle |
| [answer-template.json](answer-template.json) | Eingabefelder für die lokale Auswertung |
| [review.md](review.md) | Musterbegründung für die Nachbesprechung |

1. Ordne die Ereignisse nach UTC. Welche erlaubte Aktion verletzt die Vorgabe?
2. Welches spätere Ereignis belegt eine Ablehnung für dieselbe Person und Ressource?
3. Begrenze das beobachtete Zeitfenster. Welche weitere Quelle brauchst du, um die Ursache zu bestimmen?
4. Trage beide Ereignis-IDs in eine Kopie der JSON-Vorlage ein. Prüfe sie vom Repository-Stamm mit `python3 check_case.py meine-antwort.json`.

Die Auswertung prüft die Belege. Die Ursachenanalyse und die Wahl einer geeigneten Gegenmaßnahme gehören in deinen eigenen Bericht.
