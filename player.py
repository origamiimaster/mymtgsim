
from typing import Dict, Optional
from card import Card
from utils import Color, ZoneType
from zone import Zone


class Player:
    """Represents a player in the game"""

    def __init__(self, name: str, starting_life: int = 20):
        self.name = name
        self.life = starting_life
        self.max_hand_size = 7

        # Zones
        self.library = Zone(ZoneType.LIBRARY)
        self.hand = Zone(ZoneType.HAND)
        self.battlefield = Zone(ZoneType.BATTLEFIELD)
        self.graveyard = Zone(ZoneType.GRAVEYARD)
        self.exile = Zone(ZoneType.EXILE)

        # Mana pool (simplified - just tracks available mana)
        self.mana_pool: Dict[Color, int] = {color: 0 for color in Color}

        # Game state
        self.lands_played_this_turn = 0
        self.has_lost = False

    def draw_card(self) -> Optional[Card]:
        """Draw a card from library to hand"""
        pass
        # raise NotImplementedError
        # if len(self.library) > 0:
        #     card = self.library.cards[0]
        #     self.library.remove(card)
        #     self.hand.add(card)
        #     print(f"{self.name} draws {card.name}")
        #     return card
        # else:
        #     print(f"{self.name} cannot draw - library is empty!")
        #     self.has_lost = True
        #     return None

    # def lose_life(self, amount: int):
    #     """Lose life"""
    #     self.life -= amount
    #     print(f"{self.name} loses {amount} life (now at {self.life})")
    #     if self.life <= 0:
    #         self.has_lost = True

    # def gain_life(self, amount: int):
    #     """Gain life"""
    #     self.life += amount
    #     print(f"{self.name} gains {amount} life (now at {self.life})")

    def untap_all(self):
        """Untap all permanents"""
        pass
        # raise NotImplementedError
        # for card in self.battlefield:
        #     card.untap()
        #     if card.is_creature():
        #         card.summoning_sick = False

    # def clear_mana_pool(self):
    #     """Empty mana pool"""
    #     for color in Color:
    #         self.mana_pool[color] = 0

    # def add_mana(self, color: Color, amount: int = 1):
    #     """Add mana to pool"""
    #     self.mana_pool[color] += amount

    # def can_pay_mana(self, cost: ManaCost) -> bool:
    #     """Check if player can pay a mana cost"""
    #     # Simplified: check colored requirements first
    #     if (self.mana_pool[Color.WHITE] < cost.white or
    #         self.mana_pool[Color.BLUE] < cost.blue or
    #         self.mana_pool[Color.BLACK] < cost.black or
    #         self.mana_pool[Color.RED] < cost.red or
    #             self.mana_pool[Color.GREEN] < cost.green):
    #         return False

    #     # Check total mana for generic cost
    #     total_available = sum(self.mana_pool.values())
    #     total_needed = cost.total_cmc()
    #     return total_available >= total_needed

    # def pay_mana(self, cost: ManaCost) -> bool:
    #     """Pay mana cost (simplified)"""
    #     if not self.can_pay_mana(cost):
    #         return False

    #     # Pay colored mana
    #     self.mana_pool[Color.WHITE] -= cost.white
    #     self.mana_pool[Color.BLUE] -= cost.blue
    #     self.mana_pool[Color.BLACK] -= cost.black
    #     self.mana_pool[Color.RED] -= cost.red
    #     self.mana_pool[Color.GREEN] -= cost.green

    #     # Pay generic from any remaining mana
    #     generic_needed = cost.generic
    #     for color in Color:
    #         if generic_needed <= 0:
    #             break
    #         available = self.mana_pool[color]
    #         to_pay = min(available, generic_needed)
    #         self.mana_pool[color] -= to_pay
    #         generic_needed -= to_pay

    #     return True

    def __str__(self):
        return f"{self.name} (Life: {self.life})"
