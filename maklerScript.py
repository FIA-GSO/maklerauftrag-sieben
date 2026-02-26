# PEP 8: Moduldocstring steht ganz oben vor allen Imports (Abschnitt: Imports)

import os  # PEP 8: Imports stehen nach dem Moduldocstring, einzeln pro Zeile

# Methode Berechne_raumflaeche durch UnitTest prüfen

def berechne_raumflaeche(laenge, breite):
    """Berechnet die Fläche eines einzelnen Raumes (Schritt A2).

    Args:
        laenge (float): Länge des Raumes in Metern
        breite (float): Breite des Raumes in Metern

    Returns:
        float: Fläche des Raumes in Quadratmetern
    """
    # PEP 8: Keine Leerzeichen um '*' bei gleichrangigen Operatoren (Whitespace)
    return laenge * breite


# PEP 8: Zwei Leerzeilen zwischen Funktionen auf Modulebene (Blank Lines)
def berechne_gesamtflaeche(raeume):
    """Summiert die Flächen aller Räume (Schritt A3).

    Args:
        raeume (dict): Dictionary mit Raumnamen als Keys und Flächen als Values

    Returns:
        float: Gesamtwohnfläche in Quadratmetern
    """
    return sum(raeume.values())


# PEP 8: Zwei Leerzeilen zwischen Funktionen auf Modulebene (Blank Lines)
def berechne_angebotspreis(gesamtflaeche, quadratmeterpreis, lage_faktor=1.0):
    # PEP 8: Kein Leerzeichen um '=' bei Default-Parametern (Whitespace)
    """Berechnet Angebotspreis basierend auf Fläche und Marktfaktoren (A6).

    Args:
        gesamtflaeche (float): Gesamtwohnfläche in m²
        quadratmeterpreis (float): Basis-Quadratmeterpreis der Region in €/m²
        lage_faktor (float): Multiplikator für Lagequalität
                            (z.B. 1.2 für gute Lage, 0.9 für schlechte)

    Returns:
        float: Berechneter Angebotspreis in Euro
    """
    return gesamtflaeche * quadratmeterpreis * lage_faktor


# PEP 8: Zwei Leerzeilen zwischen Funktionen auf Modulebene (Blank Lines)
def immobilienwertermittlung():
    """Hauptprogramm zur Immobilienwertermittlung gemäß Algorithmus.

    Führt alle Schritte A1 bis A7 durch:
    - A1: Datenerhebung
    - A2: Flächenberechnung Einzelräume
    - A3: Gesamtflächenberechnung
    - A4: Qualitative Bewertung
    - A5: Marktanalyse
    - A6: Angebotspreis-Ermittlung
    - A7: Ergebnisausgabe
    """
    # PEP 8: os.system() innerhalb der Funktion, nicht auf Modulebene
    # (Programming Recommendations: Kein Code mit Seiteneffekten auf Modulebene)
    os.system("cls")

    print("=" * 60)
    print("Immobilienwertermittlung - Algorithmus")
    print("=" * 60)
    print()

    # Schritt A1: Datenerhebung (Eingabe der Raummaße)
    # PEP 8: Kommentare beginnen mit '# ' (ein Leerzeichen nach '#') (Comments)
    print("Schritt A1: Datenerhebung (Raummaße)")
    print("-" * 60)

    while True:
        try:
            anzahl_raeume = int(input("Wie viele Räume hat die Wohnung? "))
            if anzahl_raeume > 0:
                break
            print("Bitte geben Sie eine positive Zahl ein.")
        except ValueError:
            print("Ungültige Eingabe. Bitte geben Sie eine Zahl ein.")
    print()

    raeume = {}

    for i in range(anzahl_raeume):
        print(f"Raum {i + 1}:")
        # PEP 8: Leerzeichen um '+' bei Operatoren (i + 1 statt i+1) (Whitespace)
        raum_name = input(
            "  Name des Raumes (z.B. Wohnzimmer, Küche, Bad): "
        )
        # PEP 8: Lange Zeilen mit impliziter Fortsetzung in Klammern umbrechen
        # (Maximum Line Length: max. 79 Zeichen)

        while True:
            try:
                laenge = float(input("  Länge in Metern: "))
                breite = float(input("  Breite in Metern: "))
                if laenge > 0 and breite > 0:
                    break
                print("  Länge und Breite müssen positiv sein.")
            except ValueError:
                print("  Ungültige Eingabe. Bitte geben Sie Zahlen ein.")

        # Schritt A2: Flächenberechnung der Einzelräume
        flaeche = berechne_raumflaeche(laenge, breite)
        raeume[raum_name] = flaeche
        print(f"  -> Fläche: {flaeche:.2f} m²")
        print()

    # Schritt A3: Berechnung der Gesamtfläche
    gesamtflaeche = berechne_gesamtflaeche(raeume)

    print("=" * 60)
    print("Schritt A3: Gesamtflächenberechnung")
    print("-" * 60)
    print(f"Gesamtwohnfläche: {gesamtflaeche:.2f} m²")
    print()

    # Schritt A4: Kognitive Bewertung (Schnitt und Funktionalität)
    print("=" * 60)
    print("Schritt A4: Qualitative Bewertung (Schnitt & Funktionalität)")
    print("-" * 60)
    print("Bewertung der Raumaufteilung:")
    print("  1 = sehr gut")
    print("  2 = gut")
    print("  3 = durchschnittlich")
    print("  4 = unterdurchschnittlich")

    while True:
        try:
            schnitt_bewertung = int(input("Bewertung eingeben: "))
            if 1 <= schnitt_bewertung <= 4:
                break
            print("Bitte geben Sie eine Zahl zwischen 1 und 4 ein.")
        except ValueError:
            print("Ungültige Eingabe. Bitte geben Sie eine Zahl ein.")
    print()

    # Schritt A5: Kognitive Bewertung (Lage und Marktfaktoren)
    print("=" * 60)
    print("Schritt A5: Marktanalyse (Lage & Marktfaktoren)")
    print("-" * 60)

    while True:
        try:
            quadratmeterpreis = float(
                input("Aktueller Quadratmeterpreis in der Region (€/m²): ")
            )
            # PEP 8: Lange Zeilen in Klammern umbrechen (Maximum Line Length)
            if quadratmeterpreis > 0:
                break
            print("Der Quadratmeterpreis muss positiv sein.")
        except ValueError:
            print("Ungültige Eingabe. Bitte geben Sie eine Zahl ein.")

    print()
    print(
        "Lagefaktor eingeben:\n"
        "  (z.B. 1.2 für sehr gute Lage, 1.0 für durchschnittlich, "
        "0.8 für schlechte Lage)"
    )
    # PEP 8: String-Verkettung über implizite Zeilenfortsetzung in Klammern

    while True:
        try:
            lage_faktor = float(input("Lagefaktor: "))
            if lage_faktor > 0:
                break
            print("Der Lagefaktor muss positiv sein.")
        except ValueError:
            print("Ungültige Eingabe. Bitte geben Sie eine Zahl ein.")

    # Anpassung basierend auf Schnittbewertung
    # PEP 8: Konstanten-ähnliche Dicts mit beschreibenden Namen (Naming)
    schnitt_faktoren = {1: 1.05, 2: 1.0, 3: 0.95, 4: 0.90}
    schnitt_faktor = schnitt_faktoren.get(schnitt_bewertung, 1.0)

    # Schritt A6: Angebotspreis-Ermittlung
    gesamt_faktor = lage_faktor * schnitt_faktor
    angebotspreis = berechne_angebotspreis(
        gesamtflaeche,
        quadratmeterpreis,
        gesamt_faktor,
    )
    # PEP 8: Jedes Argument auf eigener Zeile bei mehrzeiligem Funktionsaufruf,
    # abschließendes Komma beim letzten Argument (Trailing Commas)

    # Schritt A7: Ergebnisausgabe
    print()
    print("=" * 60)
    print("Schritt A7: ERGEBNISAUSGABE")
    print("=" * 60)
    print()
    print("EINZELRÄUME:")
    print("-" * 60)
    for raum, flaeche in raeume.items():
        print(f"  {raum:.<40} {flaeche:>8.2f} m²")
    print("-" * 60)
    print(f"  {'GESAMTWOHNFLÄCHE':.<40} {gesamtflaeche:>8.2f} m²")
    print()
    print("PREISBERECHNUNG:")
    print("-" * 60)
    print(f"  Basis-Quadratmeterpreis: {quadratmeterpreis:.2f} €/m²")
    print(f"  Lagefaktor: {lage_faktor:.2f}")
    print(f"  Schnittfaktor: {schnitt_faktor:.2f}")
    print(
        f"  Effektiver Quadratmeterpreis: "
        f"{quadratmeterpreis * gesamt_faktor:.2f} €/m²"
    )
    # PEP 8: Langen f-String auf zwei Zeilen aufteilen (Maximum Line Length)
    print()
    print("=" * 60)
    print(f"  ANGEBOTSPREIS: {angebotspreis:,.2f} €")
    print("=" * 60)


# PEP 8: Zwei Leerzeilen zwischen Funktionen auf Modulebene (Blank Lines)
def beispiel_berechnung():
    """Beispielberechnung mit vordefinierten Werten."""
    print("=" * 60)
    print("Beispielberechnung")
    print("=" * 60)
    print()

    # Beispieldaten
    # PEP 8: snake_case für Variablennamen (Naming Conventions)
    raeume = {
        "Wohnzimmer": 25.0,
        "Küche": 12.0,
        "Schlafzimmer": 18.0,
        "Bad": 8.0,
        "Flur": 6.0,
    }
    # PEP 8: Abschließendes Komma im mehrzeiligen Dict (Trailing Commas)

    print("Beispiel-Wohnung:")
    for raum, flaeche in raeume.items():
        print(f"  {raum}: {flaeche:.2f} m²")

    gesamtflaeche = berechne_gesamtflaeche(raeume)
    print(f"\nGesamtfläche: {gesamtflaeche:.2f} m²")

    quadratmeterpreis = 3500.0
    lage_faktor = 1.1
    schnitt_faktor = 1.0

    gesamt_faktor = lage_faktor * schnitt_faktor
    angebotspreis = berechne_angebotspreis(
        gesamtflaeche,
        quadratmeterpreis,
        gesamt_faktor,
    )
    # PEP 8: Jedes Argument auf eigener Zeile (Maximum Line Length / Indentation)

    print(f"\nQuadratmeterpreis: {quadratmeterpreis:.2f} €/m²")
    print(f"Lagefaktor: {lage_faktor:.2f}")
    print(f"Schnittfaktor: {schnitt_faktor:.2f}")
    print(f"\nAngebotspreis: {angebotspreis:,.2f} €")
    print("=" * 60)


# PEP 8: Zwei Leerzeilen zwischen Funktionen auf Modulebene (Blank Lines)
def main():
    """Hauptfunktion mit Menüauswahl.

    Diese Funktion wird beim Start des Programms ausgeführt und bietet
    dem Benutzer ein Menü zur Auswahl zwischen interaktiver Berechnung
    und Beispielberechnung.
    """
    print("╔" + "═" * 58 + "╗")
    print("║" + " " * 10 + "IMMOBILIENWERTERMITTLUNG" + " " * 24 + "║")
    print("╚" + "═" * 58 + "╝")
    print()
    print("Wählen Sie eine Option:")
    print()
    print("  [1] Interaktive Immobilienwertermittlung")
    print("  [2] Beispielberechnung anzeigen")
    print("  [3] Programm beenden")
    print()

    while True:
        wahl = input("Ihre Wahl (1, 2 oder 3): ").strip()
        print()

        if wahl == "1":
            try:
                immobilienwertermittlung()
            except KeyboardInterrupt:
                print("\n\nAbbruch durch Benutzer.")
            break
        elif wahl == "2":
            beispiel_berechnung()
            break
        elif wahl == "3":
            print("Programm wird beendet. Auf Wiedersehen!")
            break
        else:
            print("Ungültige Eingabe. Bitte wählen Sie 1, 2 oder 3.")


# PEP 8: if __name__ == "__main__": am Ende des Moduls (Module Level)
if __name__ == "__main__":
    main()
