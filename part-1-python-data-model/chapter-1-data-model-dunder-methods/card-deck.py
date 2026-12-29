import collections
from random import choice

# use namedtuple to build classes of objects that are just bundles of attributes with no custom methods
Card = collections.namedtuple("Card", ["rank", "suit"])


class FrenchDeck:
    def __init__(self):
        self.ranks = [str(n) for n in range(2, 11)] + list("JQKA")
        self.suits = ["spades", "diamonds", "clubs", "hearts"]
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, position):
        return self._cards[position]


beer_card = Card("7", "diamonds")
print(beer_card)  # Output: Card(rank='7', suit='diamonds')

deck = FrenchDeck()
print(len(deck))  # Output: 52

# get a random item from a sequence:
print(choice(deck))  # Randomly selects a card from the deck

"""
By implementing the special methods __len__ and __getitem__, our FrenchDeck
behaves  like  a  standard  Python  sequence,  allowing  it  to  benefit  from  core  language
features  (e.g.,  iteration  and  slicing)  and  from  the  standard  library,  as  shown  by  the
examples  using  random.choice,  reversed,  and  sorted
"""
print(deck[:3])
print(deck[12::13])


