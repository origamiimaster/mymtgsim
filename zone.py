from card import Card
from utils import ZoneType


class Zone:
    """Represents a game zone (hand, battlefield, graveyard, etc.)"""

    def __init__(self, zone_type: ZoneType):
        self.zone_type = zone_type
        self.cards: list[Card] = []

    def add(self, card: Card):
        self.cards.append(card)
        card.zone = self.zone_type

    def remove(self, card: Card) -> bool:
        if card in self.cards:
            self.cards.remove(card)
            return True
        return False

    def __len__(self):
        return len(self.cards)

    def __iter__(self):
        return iter(self.cards)
