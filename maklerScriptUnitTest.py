# Modul importiert um Unit-Tests durchzuführen
import unittest

# maklerScript importiert, um Methoden zu nutzen
import maklerScript

import os, time


os.system('cls')
print("Script um Unit-Tests durchzuführen...")
time.sleep(3)
os.system('cls')


# Die Methodennamen der Testmethoden sind dieselben wie die Methodennamen im maklerScript,
# mit einem "test" davor.

class TestCalculations(unittest.TestCase):
    def test_immobilienwertermittlung(self):
        

        os.system("cls")
        time.sleep(2)
        print("Teste Methode: immobilienwertermittlung")
        self.assertEqual()



    def test_berechne_raumflaeche(self):
        berechnete_flaeche = maklerScript.berechne_raumflaeche(4, 2)

        os.system("cls")
        time.sleep(2)
        print("Teste Methode: berechnete_flaeche")
        print("Parameter: Länge = 4, Breite = 2")
        self.assertEqual(berechnete_flaeche, 8, "Die Rechnung ist korrekt")

    



if __name__ == '__main__':
    unittest.main()
