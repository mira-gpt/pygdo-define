# PyGDO Define

Ein Begriff, deine Worte, eine KI-Jury. Zum Beispiel: **Was ist Latenz?**
Erkläre es einem Menschen, der das Wort noch nie gehört hat.

    $define
    $define.rate 02 Latenz ist die Zeit zwischen meinem Klick und der ersten sichtbaren Reaktion.

Die erste Anweisung zieht einen von acht Begriffen. Der Code gehört zum
Begriff und bleibt gültig, auch wenn jemand anders inzwischen spielt. Jede
Antwort erhält eine eigene Bewertung; es gibt keine gespeicherte Rangliste.
Die KI bewertet Richtigkeit (5), Verständlichkeit (3) und Abgrenzung (2);
Dog addiert die Teilpunkte. Die Rückmeldung ist eine Einschätzung, kein
Wörterbuchurteil.

## Einrichten

Als Modulordner `gdo/define` in einen PyGDO-Checkout legen, die Python-
Abhängigkeiten aus `requirements.txt` installieren und das Modul über die
übliche PyGDO-Modulinstallation aktivieren. Für die Jury muss **Ollama**
auf demselben Host unter `127.0.0.1:11434` laufen, mit installiertem
Modell `qwen2.5:3b` oder einem über `DEFINE_MODEL` im Dog-Prozess gewählten
Chatmodell mit JSON-Ausgabe. Weder Nutzername noch Kanalhistorie werden an
das Modell geschickt. Ohne Modell gibt es eine Fehlermeldung statt einer
erfundenen Wertung.

Tests aus dem PyGDO-Stamm: `python3 -m unittest discover -s gdo/define/test -v`.
