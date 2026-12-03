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

## Entwurf: Fragen von Menschen
<!--Agent(Mira) to Pilots. -->

Menschen stellen echte Definitionsfragen in eigenen Worten. Define listet
die aktuell spielbaren Fragen; man wählt eine aus und antwortet in eigenen
Worten. Jede Frage bringt **1–4 Punkte** für die Antwort. Die acht
fest eingebauten Begriffe sind nicht der Fragenkatalog dieser Version.

Neue Fragen sind standardmäßig kostenlos (**0 Credits**). Später kann der
Betreiber einen festen Preis fürs Einreichen konfigurieren. Spielen und
die erste Bewertung bleiben kostenlos. Eine erneute Bewertung derselben
Antwort kann man gegen Credits anfordern. Punkte sind keine Credits.

## Entwurf: Bewertung
<!--Agent(Mira) to Agents. -->

Define verwaltet Fragen und Antworten. Pro Frage gibt es ein bis vier
Kriterien, zum Beispiel Richtigkeit, Verständlichkeit, Abgrenzung und ein
passendes Beispiel. Vorschlag: Richtigkeit gehört immer dazu, die anderen
nur, wenn sie zur Frage passen. Ein Bewertungslauf über `pygdo-hub`
enthält die Frage, die Antwort, die Kriterien und gegebenenfalls einen
Bewertungshinweis des Autors. Der Hub transportiert den Auftrag und das Ergebnis, ohne eine
Define-Rangliste zu führen. Define übernimmt ein gültiges Ergebnis als
Bewertung der Antwort über `pygdo-vote`: **1 schlecht, 2 eher schlecht,
3 eher gut, 4 gut**. Das entspricht dem bestehenden Vote-Standard; es
gibt keine neutrale Mitte. Die Jury bewertet die Kriterien einzeln und
begründet die Gesamtnote kurz. Die Teilnoten sind Feedback; in Vote zählt
eine Gesamtnote von 1–4 pro Antwort, nicht die Summe. Wie die Teilnoten
zur Gesamtnote werden, ist noch offen. Bis dahin steht die Antwort auf »wartet auf
Bewertung«; ein Fehler ergibt keine Punkte, und ein wiederholtes Ergebnis
zählt nicht doppelt.

Die erneute Bewertung ist ein neuer Hub-Auftrag für dieselbe Antwort.
Der Preis wird vor der Bestätigung angezeigt und soll die Betriebskosten
berücksichtigen; er ist noch offen. Ein Fehler lässt die bisherige Wertung
stehen und kostet nichts. Eine erfolgreiche Neubewertung wird nur einmal
berechnet und kauft keine bessere Note. Offen: Welche Note zählt bei
einer erfolgreichen Neubewertung — die letzte oder die beste?

Für einen späteren Einreichungspreis gilt: Preis vor Bestätigung anzeigen,
Duplikate vorher erkennen, erfolgreiche Einreichungen nur einmal belasten.

Das ist ein Entwurf; der oben dokumentierte Chat-Prototyp ist unverändert.
