# EV3-Mehrzweckroboter

Python-Projekt für einen LEGO Mindstorms EV3 mit Pybricks. Das Hauptprogramm folgt einer dunklen Linie, erkennt Hindernisse, nimmt rote Objekte mit Arm und Greifer auf und gibt die Nutzlast an einer hellen Markierung wieder frei.

## Projektübersicht

| Datei | Zweck |
| --- | --- |
| `finaler_code_abgabe.py` | Empfohlenes Hauptprogramm für den EV3 |
| `robot_logic.py` | Hardwareunabhängige Sensor-, Lenk- und Geschwindigkeitslogik |
| `abstand_zur_bande.py` | Einfaches Hindernis-Stopp-Programm |
| `hauptcode_teststrecke.py` | Eigenständige Linienfolger-Teststrecke |
| `ketten_optimierung.py` | Eigenständige Linienfolger-Variante |
| `tests.py` | Derzeit nicht ausführbar: enthält ungelöste Merge-Konfliktmarker |

Die drei Test-/Beispielprogramme initialisieren eigene Hardware und sind Alternativen, keine Module, die zusammen mit dem Hauptprogramm gestartet werden sollen. `robot_logic.py` muss mit dem Hauptprogramm auf den Brick kopiert werden.

## Hardware und Anschlüsse

| Gerät | Anschluss |
| --- | --- |
| Linker Fahrmotor | D |
| Rechter Fahrmotor | A |
| Arm-Motor | B |
| Greifer-Motor | C |
| Linker Farbsensor | S1 |
| Rechter Farbsensor | S2 |
| Mittlerer Farbsensor | S4 |
| Ultraschallsensor | S3 |

Das Hauptprogramm kalibriert den Linien-Schwellenwert beim Start anhand der gemessenen Reflexion. Für zuverlässige Ergebnisse auf einer Teststrecke starten die Sensoren über einer hellen Fläche und prüfen, dass die schwarze Linie deutlich dunkler ist. Die Freigabe ist an eine erkannte Linie vor einer hellen Fläche gekoppelt.

## Start

1. Pybricks-fähige EV3-Firmware installieren und die Hardware wie oben verbinden.
2. `finaler_code_abgabe.py` und `robot_logic.py` gemeinsam in denselben Ordner auf dem Brick übertragen.
3. Das Hauptprogramm starten. Es initialisiert Sensoren, kalibriert die Linie und setzt Arm sowie Greifer in Ausgangsposition.

Die VS-Code-Konfiguration unter `.vscode/` verwendet die EV3-MicroPython-Erweiterung und startet `finaler_code_abgabe.py` auf dem Brick.

## Verhalten des Hauptprogramms

- Drei Farbsensoren steuern die Linienverfolgung; ein adaptiver Schwellenwert wird begrenzt, damit eine erkannte Linie nicht die Kalibrierung auf null zieht.
- Bei Linienverlust sucht der Roboter abwechselnd in beide Richtungen.
- Bei einem Ultraschallabstand unter 180 mm hält der Roboter an, zieht sich zurück und dreht um.
- Rote Objekte können aufgenommen werden. Eine Freigabe wird erst nach Linienkontakt auf einer ausreichend hellen Fläche ausgelöst.
- Die Geschwindigkeitsanpassung berücksichtigt Nutzlast, Helligkeit und eine Steigungsschätzung. Die Steigungsschätzung rechnet Motorwinkelgeschwindigkeit in dieselbe Einheit wie die Fahrgeschwindigkeit um.
- Statusmeldungen erscheinen auf dem Brick-Display; Signaltöne werden für Ereignisse statt in jedem Fahrzyklus abgespielt.

## Tests und Grenzen

`robot_logic.py` enthält hardwareunabhängige Funktionen. Eine automatisierte lokale Test-Suite fehlt derzeit, weil `tests.py` ungelöste Merge-Konflikte enthält. Der EV3-Code benötigt Pybricks und echte Sensoren/Motoren; eine lokale Syntax- oder Logikprüfung ersetzt keinen Test auf dem Roboter. Vor einem autonomen Lauf Motor-Richtung, Sensorwerte, Greiferbewegung und Hindernisreaktion bei niedriger Geschwindigkeit kontrollieren.

## Projektpflege

Python-Cache- und virtuelle Umgebungsdateien sind in `.gitignore` ausgeschlossen. Eine externe Lizenz ist nicht festgelegt.



