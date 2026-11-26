from copyist.letters.core import CoreLetter
from copyist.utils.constants import ALPHABET


class CoreSampleContainer:
    """Contains upper and lower pre-processed letters in core phase of pipeline."""
    def __init__(self, letter_list: list[CoreLetter] , user_id: str) -> None:
        self.letters = []*52

        for i in range(52):
            self.letters[i] = next(letter for letter in letter_list if letter.alphabet_loc == i).alphabet_loc

    def return_letter(self, character):
        return(self.letters[ALPHABET.index(character)])
