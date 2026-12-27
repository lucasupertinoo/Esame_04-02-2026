from dataclasses import dataclass

@dataclass
class Artist:
    artist_id: int
    name: str
    num_objects: int


    def __eq__(self, other):
        return isinstance(other, Artist) and self.artist_id == other.artist_id

    def __hash__(self):
        return hash(self.artist_id)

    def __str__(self):
        return f"{self.name} (ID: {self.artist_id})"

    def __repr__(self):
        return self.__str__()
