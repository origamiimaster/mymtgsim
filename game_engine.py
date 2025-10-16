from ui import GameDisplay
from enum import Enum
from typing import List, Optional, Dict
from dataclasses import dataclass, field

from choice import PassPriorityChoice, Result, SpellCastChoice
# from ui import user_make_choice
from card import Card, CastThisCard
from utils import Phase, Color
from zone import Zone
from player import Player


class Ability:
    name: str
    pass


class TriggeredAbility(Ability):
    pass


class Spell:
    def __init__(
        self,
        card: Card,
        casting_method: CastThisCard,
        modes_chosen: list[Result] = [],

    ) -> None:
        self.card = card
        self.casting_method = casting_method
        self.modes_chosen = modes_chosen

    @property
    def name(self) -> str:
        return self.card.name


StackItem = Spell | Ability


class Stack:
    """The stack for spells and abilities"""

    def __init__(self):
        self.items: List[StackItem] = []

    def push(self, card: StackItem):
        """Add spell/ability to stack"""
        self.items.append(card)
        print(f"  -> {card.name} added to stack")

    def pop(self) -> Optional[StackItem]:
        """Resolve top item on stack"""
        if self.items:
            return self.items.pop()
        return None

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)


class Game:
    """Main game controller"""

    def __init__(self, player1: Player, player2: Player):
        self.players = [player1, player2]
        self.active_player_idx = 0
        self.turn_number = 0
        self.phase = Phase.UNTAP
        self.stack = Stack()
        self.game_over = False
        self.triggered_abilities_to_order: list[TriggeredAbility] = []

    @property
    def active_player(self) -> Player:
        return self.players[self.active_player_idx]

    @property
    def non_active_player(self) -> Player:
        return self.players[1 - self.active_player_idx]

    def start_game(self):
        """Initialize the game"""
        print("=" * 60)
        print("STARTING GAME")
        print("=" * 60)

        # Each player draws 7 cards
        for player in self.players:
            for _ in range(7):
                player.draw_card()

        print(f"\n{self.active_player.name} goes first!")
        self.next_turn()

    def next_turn(self):
        """Advance to next turn"""
        self.turn_number += 1
        self.phase = Phase.UNTAP
        print(f"\n{'=' * 60}")
        print(f"TURN {self.turn_number} - {self.active_player.name}'s turn")
        print(f"{'=' * 60}")
        self.run_turn()

    def check_triggered_abilities_phase(self):
        self.phase
        self.ui.update()
        # raise NotImplementedError

    def manage_player_priority(self):
        players_have_passed = {player_idx: False for player_idx in range(len(self.players))}
        # Before any players get priority, we check state based actions.
        player_idx_with_priority = self.active_player_idx

        # TODO: Debug this
        while not all(players_have_passed.values()):
            self.check_state_based_actions()
            priorityChoice = PassPriorityChoice()
            result = self.ui.user_make_choice(priorityChoice, self.players[player_idx_with_priority])
            # 1 indexing??? TODO: Determine if this is worth switching
            if result.chosen_option == 1:
                # Pass priority:
                players_have_passed[player_idx_with_priority] = True
                player_idx_with_priority = 1 - player_idx_with_priority
            else:
                # Don't pass priority
                if result.chosen_option == 2:
                    # Cast a spell
                    cast_methods = []
                    for card in self.players[player_idx_with_priority].hand:
                        for cast_method in card.cast_methods:
                            cast_methods.append(cast_method)
                    spellCastChoice = SpellCastChoice(cast_methods)
                    spell_cast_result: Result = self.ui.user_make_choice(
                        spellCastChoice,
                        self.players[player_idx_with_priority]
                    )
                    print(spell_cast_result)
                    card_method_being_cast: CastThisCard = cast_methods[spell_cast_result.chosen_option - 1]
                    print(card_method_being_cast)
                    card_being_cast = card_method_being_cast.card
                    print(card_being_cast)
                    if card_method_being_cast.can_cast_this_card(game, self.players[player_idx_with_priority]):
                        print("Casting card")
                        spell = Spell(card_being_cast, card_method_being_cast)
                        self.stack.push(spell)
                        self.ui.update()
                        mode_results = []
                        for mode_choice in card_method_being_cast.mode_choices:
                            mode_result: Result = self.ui.user_make_choice(
                                mode_choice,
                                self.players[player_idx_with_priority]
                            )
                            mode_results.append(mode_result)
                        spell.modes_chosen = mode_results

                        additional_cost_results = []
                        for additional_cost_choice in card_method_being_cast.additional_costs:
                            mode_result: Result = self.ui.user_make_choice(
                                mode_choice,
                                self.players[player_idx_with_priority]
                            )
                            mode_results.append(mode_result)
                        spell.modes_chosen = mode_results

                        print("DONE")

                    else:
                        print("Can't cast this card now")
                        raise ValueError("Illegal cast")

                elif result.chosen_option == 3:
                    # Activate an ability
                    raise NotImplementedError
                elif result.chosen_option == 4:
                    # Play a land
                    raise NotImplementedError
                elif result.chosen_option == 5:
                    # Other ????
                    raise NotImplementedError

                self.ui.update()
                players_have_passed[1 - player_idx_with_priority] = False
                players_have_passed[player_idx_with_priority] = False

        self.resolve_spell_or_pass_turn()

    def resolve_spell_or_pass_turn(self):
        if self.stack.is_empty():
            # Move to next phase, we don't need to give anyone priority
            pass
        else:
            # Something on the stack. Call resolve, and then
            self.resolve_stack_once()

    def resolve_stack_once(self):
        # TODO: Actually resolve the stack...
        stack_item = self.stack.pop()
        # Do something
        # stack_item.resolve()
        # Then, go back to active player
        self.ui.update()
        self.manage_player_priority()

    def run_turn(self):
        """Execute phases of a turn"""

        # UNTAP
        self.phase = Phase.UNTAP
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        self.active_player.untap_all()
        self.ui.update()
        self.check_triggered_abilities_phase()

        # UPKEEP
        self.phase = Phase.UPKEEP
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        # TODO: Handle triggered abilities
        self.check_triggered_abilities_phase()
        # Priority for players
        self.manage_player_priority()

        assert self.stack.is_empty()

        # DRAW
        self.phase = Phase.DRAW
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        self.active_player.draw_card()
        self.check_triggered_abilities_phase()
        self.manage_player_priority()

        assert self.stack.is_empty()

        # MAIN PHASE 1
        self.phase = Phase.MAIN_1
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        self.check_triggered_abilities_phase()
        self.manage_player_priority()

        assert self.stack.is_empty()

        # COMBAT (simplified for now)
        self.phase = Phase.COMBAT_BEGIN
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        self.check_triggered_abilities_phase()
        # TODO: Check this...
        self.combat_phase()

        assert self.stack.is_empty()

        # MAIN PHASE 2
        self.phase = Phase.MAIN_2
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        self.check_triggered_abilities_phase()
        self.manage_player_priority()

        assert self.stack.is_empty()

        # END
        self.phase = Phase.END
        print(f"\n--- {self.phase.value.upper()} PHASE ---")
        self.check_triggered_abilities_phase()
        self.manage_player_priority()

        assert self.stack.is_empty()

        # CLEANUP
        self.phase = Phase.CLEANUP
        # TODO: Make this work
        self.cleanup_phase()

        # Switch active player
        self.active_player_idx = 1 - self.active_player_idx
        self.next_turn()

    def combat_phase(self):
        """Handle combat phase (simplified)"""
        # raise NotImplementedError
        pass

    def check_state_based_actions(self):
        """Check state-based actions (creature death, player loss, etc.)"""
        # raise ValueError("Gotta figure this out")
        pass


# ============================================================================
# EXAMPLE USAGE
# ============================================================================
if __name__ == "__main__":
    import tkinter as tk
    from tkinter import *
    from tkinter import ttk
    from card import Mountain, Lightning_Bolt
    root = tk.Tk()
    game = Game(Player("Sebastian", 20), Player("Computer", 20))
    game.players[0].battlefield.add(
        Mountain(game.players[0])
    )

    game.players[1].battlefield.add(
        Mountain(game.players[1])
    )
    game.players[0].hand.add(
        Mountain(game.players[0])
    )
    game.players[0].hand.add(
        Lightning_Bolt(game.players[0])
    )
    display = GameDisplay(game, root)

    game.ui = display
    game.start_game()
    root.mainloop()
