from typing import List
from utils import CardSuperType, CardSubType, CardType, OptionalAdditionalCost, Phase, TargetRequirement, TargetType, ZoneType, ManaCost


class Card:
    zone: ZoneType | None

    def __init__(
        self,
        name: str,
        owner: "Player",
        supertypes: list[CardSuperType],
        types: list[CardType],
        subtypes: list[CardSubType],
    ):
        self.name = name
        self.owner = owner
        self.cast_methods: list[CastThisCard] = []
        self.supertypes = supertypes
        self.types = types
        self.subtypes = subtypes


class Mountain(Card):
    def __init__(self, owner: "Player"):
        super().__init__(
            "Mountain",
            owner,
            [CardSuperType.BASIC],
            [CardType.LAND],
            [CardSubType.MOUNTAIN],
        )
        self.cast_methods = []


class Lightning_Bolt(Card):
    def __init__(self, owner: "Player"):
        super().__init__("Lightning Bolt", owner, [], [CardType.INSTANT], [])
        self.cast_methods = [
            CastInstantSpeed(
                self,
                ManaCost(red=1),
                None,
                [],
                [TargetRequirement(
                    TargetType.ANY_DAMAGE
                )]
            )
        ]


class CastThisCard:
    def __init__(
        self,
        card: "Card",
        mana_cost: ManaCost,
        additional_costs: list[OptionalAdditionalCost] = [],
        mode_choices: List['Modes'] = [],
        targets: List[TargetRequirement] = [],
    ):
        self.card = card
        self.mana_cost = mana_cost
        self.additional_costs = additional_costs
        self.mode_choices = mode_choices
        self.targets = targets

    def can_cast_this_card(self, game: "Game", player: "Player"):
        if player == game.active_player:
            return True
        return False

    # def cast_card(self):
    #     # Move this to the stack...
    #     pass

    # def choose_modes(self):
    #     # Choose which modes
    #     pass

    # TODO: Ignored because no splice in standard
    # def choose_splice(self):
    #     # Splice into the spell
    #     pass

    def choose_additional_costs(self):
        # kicker, buyback, so on
        pass

    def choose_x(self):
        # How much do you pay for X
        pass

    def choose_hybrid_costs(self):
        # How to pay for split mana symbols
        pass

    def choose_phyrexian_costs(self):
        # How to pay for phyrexian mana symbols
        pass

    def choose_targets(self):
        # Choose appropriate spell targets if applicable.
        pass

    def choose_divide_or_distribute_effect(self):
        pass

    def check_legal_cast(self):
        # Complicated lol
        pass

    def figure_out_total_costs(self):
        pass

    def opportunity_to_activate_mana_abilities(self):
        # 601.2g If the total cost includes a mana payment, the player then has a chance to activate mana abilities (see rule 605, “Mana Abilities”).
        # Mana abilities must be activated before costs are paid.
        pass

    def pay_costs(self):
        pass

    def modify_characteristics_applies(self):
        # 601.2i Once the steps described in 601.2a–h are completed, effects that modify the characteristics of the spell as it’s cast are applied, then the spell becomes cast. Any abilities that trigger when a spell is cast or put onto the stack trigger at this time. If the spell’s controller had priority before casting it, they get priority.
        pass

    def spell_becomes_cast(self):
        # apply any cast triggers here I guess???
        pass


class CastSorcerySpeed(CastThisCard):
    def can_cast_this_card(self, game: "Game", player: "Player"):
        if game.phase in (Phase.MAIN_1, Phase.MAIN_2) and game.stack.is_empty() and player == game.active_player:
            return True
        return False


class CastInstantSpeed(CastThisCard):
    pass


# # # class Card:
# # #     """Base class for all cards"""

# # #     def __init__(self, name: str, card_types: List[CardType], mana_cost: ManaCost,
# # #                  owner: 'Player', power: int = None, toughness: int = None):
# # #         self.name = name
# # #         self.card_types = card_types
# # #         self.mana_cost = mana_cost
# # #         self.owner = owner
# # #         self.controller = owner

# # #         # For creatures
# # #         self.power = power
# # #         self.toughness = toughness
# # #         self.current_power = power
# # #         self.current_toughness = toughness
# # #         self.damage = 0

# # #         # State
# # #         self.tapped = False
# # #         self.summoning_sick = False
# # #         self.zone: Optional[ZoneType] = None

# # #         # Combat
# # #         self.attacking = False
# # #         self.blocking: Optional['Card'] = None
# # #         self.blocked_by: List['Card'] = field(default_factory=list)

# # #     def is_creature(self) -> bool:
# # #         return CardType.CREATURE in self.card_types

# # #     def is_land(self) -> bool:
# # #         return CardType.LAND in self.card_types

# # #     def can_tap(self) -> bool:
# # #         return not self.tapped and self.zone == ZoneType.BATTLEFIELD

# # #     def tap(self):
# # #         if self.can_tap():
# # #             self.tapped = True
# # #             return True
# # #         return False

# # #     def untap(self):
# # #         self.tapped = False

# # #     def deal_damage(self, amount: int):
# # #         """Deal damage to this creature"""
# # #         if self.is_creature():
# # #             self.damage += amount

# # #     def should_die(self) -> bool:
# # #         """Check if creature should die due to damage or 0 toughness"""
# # #         if not self.is_creature():
# # #             return False
# # #         return self.damage >= self.current_toughness or self.current_toughness <= 0

# # #     def reset_damage(self):
# # #         """Reset damage (happens during cleanup)"""
# # #         self.damage = 0

# # #     def __str__(self):
# # #         if self.is_creature():
# # #             return f"{self.name} ({self.mana_cost}) {self.current_power}/{self.current_toughness}"
# # #         return f"{self.name} ({self.mana_cost})"

# # #     def __repr__(self):
# # #         return self.__str__()
