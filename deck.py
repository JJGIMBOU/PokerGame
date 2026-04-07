import random
class PlayingCard:
    SUITS = ["♥", "♦", "♣", "♠"]
    RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    def __init__(self, suit, rank): #use docstrings for the midterm
        # check if suit is valid
        if suit not in self.SUITS:
            raise ValueError(f"Invalid suit {suit}")
        if rank not in self.RANKS:
            raise ValueError(f"Invalid rank {rank}")
        self._suit = suit
        self._rank = rank

    @property
    def suit(self):
        return self._suit

    @property
    def rank(self):
        return self._rank

    def __gt__(self, other):
        return PlayingCard.RANKS.index(self._rank) > PlayingCard.RANKS.index(other.rank)

    def __str__(self):
        return f"{self.rank}{self.suit}"
    def __repr__(self):
        return self.__str__()

class Deck:
    def __init__(self):
        self._cards = []
        for suit in PlayingCard.SUITS:
            for rank in PlayingCard.RANKS:
                self._cards.append(PlayingCard(suit, rank))
    @property
    def cards(self):
        return self._cards #anti cheat 1

    def __str__(self):
        return str(self.cards)

    @property
    def cards(self):
        return tuple(self._cards) #anti cheat 2

    def shuffle(self):
        random.shuffle(self._cards)

    def deal(self):
        return self._cards.pop(0)


if __name__ == "__main__":
    deck = PlayingCard()
    print(deck)
    print(deck)
    card = PlayingCard("♦", "7")
    print(card)
    # card.rank = "A" cheating is impossible with @property
    deck = Deck()
    print(deck)
    #deck.cards.append(card) # cheater found another way
    #print(deck)
    deck.shuffle()
    print(deck)
    card = deck.deal()
    print(card)
    print(deck)