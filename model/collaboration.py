from database.DAO import DAO
from dataclasses import dataclass
from model.author import Author

@dataclass
class Collaboration:
    autore1 : Author # Object Reletional Mapping (ORM), anzichè memorizzare l'id dell'autore, memorizzo direttamente l'ogetto della classe
    autore2 : Author
    p : int


    def __str__(self):
        return f"{self.autore1} - {self.autore2}: {self.p}"