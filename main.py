import sqlite3
from dataclasses import dataclass


@dataclass
class Osoba:
    id: int
    imie: str
    wiek: int




class BazaDanych:
    def __init__(self, nazwa_pliku: str = "baza.db"):
        self.nazwa_pliku = nazwa_pliku
        self._utworz_tabele()


    def _polaczenie(self):
        conn = sqlite3.connect(self.nazwa_pliku)
        conn.row_factory = sqlite3.Row
        return conn


    def _utworz_tabele(self):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS osoby (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    imie TEXT,
                    wiek INTEGER
                )
            """)
            conn.commit()


    def dodaj_osobe(self, imie: str, wiek: int) -> None:
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO osoby (imie, wiek) VALUES (?, ?)",
                (imie, wiek)
            )
            conn.commit()


    def pobierz_osoby(self):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM osoby")
            rekordy = cursor.fetchall()
            return [
                Osoba(id=r["id"], imie=r["imie"], wiek=r["wiek"])
                for r in rekordy
            ]


# ------------------------------------------------------------------------------


baza = BazaDanych()


baza.dodaj_osobe("Ala", 25)
baza.dodaj_osobe("Jan", 30)


osoby = baza.pobierz_osoby()


for osoba in osoby:
    print(f"ID: {osoba.id} | Imię: {osoba.imie} | Wiek: {osoba.wiek}")

# -by petrish-

