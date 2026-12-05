# Junior Penetration Tester — Learning Journal

A personal cybersecurity learning portfolio for authorized TryHackMe labs. This repository is a learning journal, not evidence of certification or completed rooms.

## Learning roadmap
- [ ] Networking and Linux fundamentals
- [ ] Web security fundamentals
- [ ] Authorized lab methodology
- [ ] Vulnerability reporting and remediation

Use the [lab report template](templates/lab-report.md) to record actual progress. Do not publish flags, credentials, restricted walkthroughs or real target data.

## Eigene Fallübung · Wer durfte nach dem Rollenwechsel noch zugreifen?

Die [Fallakte zum Zugriffsreview](cases/access-review/README.md) enthält ein Änderungsticket als Ausgangslage, fünf fiktive Audit-Ereignisse und eine ausfüllbare Antwortdatei. Prüfe, wann Zugriff belegt ist, welcher Eintrag die spätere Ablehnung zeigt und welche Information zur Ursachenklärung fehlt. Die Übung wurde für dieses Journal erstellt und ist unabhängig von den TryHackMe-Räumen.

```bash
cp cases/access-review/answer-template.json meine-antwort.json
# Ereignis-IDs aus der Fallakte in meine-antwort.json eintragen
python3 check_case.py meine-antwort.json
python3 -m unittest discover -s tests
```

Der Prüfer unterscheidet korrekte Belege (Exitcode 0), fachlich unpassende Antworten (1) und unlesbare oder ungültige Eingaben (2). Die [Nachbesprechung](cases/access-review/review.md) erklärt, wie weit die Schlussfolgerung aus den vorhandenen Daten trägt.
