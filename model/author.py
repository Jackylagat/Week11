from dataclasses import dataclass
# Questo file di solito non ci viene dato

@dataclass
class Author:
    author_id : int
    name : str

    def __str__(self):
        return f"{self.name} ({self.author_id})"

    def __hash__(self):
        return hash(self.author_id)