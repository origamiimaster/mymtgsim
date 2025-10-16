from dataclasses import dataclass

from enum import Flag, Enum, auto


class TargetType(Flag):
    """Types of things that can be targeted, combinable with | operator"""
    CREATURE = auto()
    PLAYER = auto()
    PLANESWALKER = auto()
    ARTIFACT = auto()
    ENCHANTMENT = auto()
    LAND = auto()
    INSTANT = auto()
    SORCERY = auto()
    TRIGGERED_ABILITY = auto()
    ACTIVATED_ABILITY = auto()

    # Convenient combinations
    PERMANENT = CREATURE | ARTIFACT | ENCHANTMENT | LAND | PLANESWALKER
    SPELL = INSTANT | SORCERY
    ANY = CREATURE | PLAYER | PLANESWALKER | ARTIFACT | ENCHANTMENT | LAND | INSTANT | SORCERY
    ANY_DAMAGE = CREATURE | PLAYER | PLANESWALKER


@dataclass
class TargetRequirement:
    """Represents a single targeting requirement"""
    allowed_types: TargetType
    min_targets: int = 1
    max_targets: int = 1

    @property
    def is_optional(self) -> bool:
        return self.min_targets == 0

    @property
    def is_required(self) -> bool:
        return self.min_targets > 0


class CardSuperType(Enum):
    BASIC = "basic"


class CardType(Enum):
    CREATURE = "creature"
    INSTANT = "instant"
    SORCERY = "sorcery"
    ENCHANTMENT = "enchantment"
    ARTIFACT = "artifact"
    PLANESWALKER = "planeswalker"
    LAND = "land"


class CardSubType(Enum):
    MOUNTAIN = "mountain"


class ZoneType(Enum):
    LIBRARY = "library"
    HAND = "hand"
    BATTLEFIELD = "battlefield"
    GRAVEYARD = "graveyard"
    EXILE = "exile"
    STACK = "stack"
    COMMAND = "command"


class Phase(Enum):
    UNTAP = "untap"
    UPKEEP = "upkeep"
    DRAW = "draw"
    MAIN_1 = "main_1"
    COMBAT_BEGIN = "combat_begin"
    COMBAT_ATTACKERS = "combat_attackers"
    COMBAT_BLOCKERS = "combat_blockers"
    COMBAT_DAMAGE = "combat_damage"
    COMBAT_END = "combat_end"
    MAIN_2 = "main_2"
    END = "end"
    CLEANUP = "cleanup"


class Color(Enum):
    WHITE = "W"
    BLUE = "U"
    BLACK = "B"
    RED = "R"
    GREEN = "G"
    COLORLESS = "C"


@dataclass
class ManaCost:
    """Represents mana cost with colored and generic mana"""
    # TODO: Add colorless mana...
    # TODO: Support X mana costs somehow
    # TODO: Support hybrid costs
    # TODO: Support phyrexian mana costs
    generic: int = 0
    white: int = 0
    blue: int = 0
    black: int = 0
    red: int = 0
    green: int = 0

    def total_cmc(self) -> int:
        """Converted mana cost (total mana value)"""
        return self.generic + self.white + self.blue + self.black + self.red + self.green

    def __str__(self):
        result = []
        if self.generic > 0:
            result.append(str(self.generic))
        if self.white > 0:
            result.append(f"W" * self.white)
        if self.blue > 0:
            result.append(f"U" * self.blue)
        if self.black > 0:
            result.append(f"B" * self.black)
        if self.red > 0:
            result.append(f"R" * self.red)
        if self.green > 0:
            result.append(f"G" * self.green)
        return "".join(result) if result else "0"

    def __add__(self, other: "ManaCost") -> "ManaCost":
        return ManaCost(
            generic=self.generic + other.generic,
            white=self.white + other.white,
            blue=self.blue + other.blue,
            black=self.black + other.black,
            red=self.red + other.red,
            green=self.green + other.green
        )


class AdditionalCostTypes(Enum):
    KICKER = "kicker"
    COLLECT_EVIDENCE = "collect evidence"
    OTHER = "other"


class AdditionalCost(ManaCost):
    pass


class RequiredAdditionalCost(AdditionalCost):
    pass


class OptionalAdditionalCost(AdditionalCost):
    pass
