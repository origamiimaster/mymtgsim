from enum import Flag, Enum, auto

from card import CastThisCard
from utils import AdditionalCost


class Option:
    pass


class CategoricalOption(Option):
    def __init__(self, text) -> None:
        self.text = text


class Choice:
    pass


class CategoricalChoice(Choice):
    def __init__(self, options: list[CategoricalOption]) -> None:
        super().__init__()
        self.options = options


class NumericalChoice(Choice):
    def __init__(self, min: int = 0, max: int | None = None) -> None:
        super().__init__()
        self.min: int | None = min
        self.max: int | None = max
        self.chosen_value: int | None = None

    def is_valid(self, number_chosen: int):
        if self.min is not None:
            if self.min > number_chosen:
                return False
        if self.max is not None:
            if self.max < number_chosen:
                return False
        return True


class Result:
    choice: Choice
    chosen_option: int

    def __init__(
        self,
        choice: Choice,
        chosen_option: int
    ) -> None:
        self.choice = choice
        self.chosen_option = chosen_option


class PassPriorityChoice(CategoricalChoice):
    def __init__(self) -> None:
        super().__init__(
            [
                CategoricalOption("Pass Priority"),
                CategoricalOption("Cast a Spell"),
                CategoricalOption("Activate an Ability"),
                CategoricalOption("Play a Land"),
                CategoricalOption("Other")
            ]
        )


class SpellCastChoice(CategoricalChoice):
    def __init__(self, options: list[CastThisCard]) -> None:
        super().__init__(
            [
                CategoricalOption(x.card.name) for x in options
            ]
        )


class AdditionalCostChoice(CategoricalChoice):
    def __init__(self, cost: AdditionalCost) -> None:
        super().__init__(
            [
                CategoricalOption(f"Pay for {cost}"),
                CategoricalOption(f"Do not pay for {cost}")
            ]
        )
