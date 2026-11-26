from dataclasses import dataclass

from copyist.letters import vertex
from copyist.utils.constants import ALPHABET


@dataclass
class CoreLetter:
    """Core letter class containing 25 OrdVertexGroups arranged in a list"""
    char: str
    captial: bool
    raw_list: list[vertex.OrdVertexGroup]
    average_list: list[tuple[float, float]]
    alphabet_loc: int

    def __post_init__(self):
        #Key function, converts individual vertices into average locations
        for vertexgroup in self.raw_list:
            self.average_list.append(vertexgroup.loc_average)

        #Clarifies the unicode character of the letter and checks if capital.
        self.char = self.raw_list[0].letter
        self.captial = self.char.isupper()

        #checks for location in alphabet
        self.alphabet_loc = ALPHABET.index(self.char.lower())
