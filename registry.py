

# ============================================================================
# CARD REGISTRY AND LOADER SYSTEM
# ============================================================================

class CardRegistry:
    """Registry to store and retrieve card definitions"""

    def __init__(self):
        self._cards: Dict[str, callable] = {}

    def register(self, name: str):
        """Decorator to register a card creation function"""
        def decorator(func):
            self._cards[name.lower()] = func
            return func
        return decorator

    def create_card(self, name: str, owner: Player) -> Optional[Card]:
        """Create a card by name"""
        card_func = self._cards.get(name.lower())
        if card_func:
            return card_func(owner)
        else:
            print(f"Warning: Card '{name}' not found in registry")
            return None

    def list_cards(self) -> List[str]:
        """List all registered card names"""
        return sorted(self._cards.keys())

    def get_cards_by_type(self, card_type: CardType) -> List[str]:
        """Get all cards of a specific type"""
        result = []
        for name in self._cards.keys():
            # Create a temporary card to check its type
            temp_card = self._cards[name](None)
            if card_type in temp_card.card_types:
                result.append(name)
        return result


# Global card registry
CARD_REGISTRY = CardRegistry()


def load_cards_from_module(module_path: str):
    """
    Load all card creation functions from a Python module.
    Automatically registers functions that start with 'create_'
    """
    import importlib
    import inspect

    try:
        module = importlib.import_module(module_path)

        # Find all functions that start with 'create_'
        for name, obj in inspect.getmembers(module, inspect.isfunction):
            if name.startswith('create_'):
                # Extract card name from function name
                card_name = name.replace('create_', '').replace('_', ' ').title()
                CARD_REGISTRY.register(card_name)(obj)

        print(f"Loaded cards from {module_path}")
    except ImportError as e:
        print(f"Could not load module {module_path}: {e}")


def load_cards_from_directory(directory: str):
    """
    Load all card modules from a directory.
    Expects Python files in the directory (e.g., cards/creatures.py, cards/instants.py)
    """
    import os
    import importlib

    if not os.path.exists(directory):
        print(f"Directory {directory} not found")
        return

    for filename in os.listdir(directory):
        if filename.endswith('.py') and not filename.startswith('__'):
            module_name = filename[:-3]  # Remove .py
            module_path = f"{directory.replace('/', '.')}.{module_name}"
            load_cards_from_module(module_path)


# ============================================================================
# DECK BUILDER HELPER
# ============================================================================

class DeckBuilder:
    """Helper class to build decks from card names"""

    def __init__(self, registry: CardRegistry):
        self.registry = registry

    def build_deck(self, owner: Player, decklist: List[tuple]) -> List[Card]:
        """
        Build a deck from a list of (card_name, quantity) tuples
        Example: [("Forest", 24), ("Grizzly Bears", 4), ("Lightning Bolt", 4)]
        """
        cards = []
        for card_name, quantity in decklist:
            for _ in range(quantity):
                card = self.registry.create_card(card_name, owner)
                if card:
                    cards.append(card)
        return cards

    def load_deck_from_file(self, owner: Player, filename: str) -> List[Card]:
        """
        Load a deck from a text file.
        Format: Each line is "quantity card_name" (e.g., "4 Lightning Bolt")
        """
        cards = []
        try:
            with open(filename, 'r') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'):  # Skip empty lines and comments
                        continue

                    parts = line.split(' ', 1)
                    if len(parts) == 2:
                        quantity = int(parts[0])
                        card_name = parts[1]

                        for _ in range(quantity):
                            card = self.registry.create_card(card_name, owner)
                            if card:
                                cards.append(card)
        except FileNotFoundError:
            print(f"Deck file {filename} not found")
        except Exception as e:
            print(f"Error loading deck: {e}")

        return cards


# # Register all the example cards we created above
    # # In practice, you'd call load_cards_from_directory('cards') instead
    # CARD_REGISTRY.register("Forest")(create_forest)
    # CARD_REGISTRY.register("Mountain")(create_mountain)
    # CARD_REGISTRY.register("Plains")(create_plains)
    # CARD_REGISTRY.register("Island")(create_island)
    # CARD_REGISTRY.register("Swamp")(create_swamp)
    # CARD_REGISTRY.register("Grizzly Bears")(create_grizzly_bears)
    # CARD_REGISTRY.register("Llanowar Elves")(create_llanowar_elves)
    # CARD_REGISTRY.register("Serra Angel")(create_serra_angel)
    # CARD_REGISTRY.register("Shock")(create_shock)
    # CARD_REGISTRY.register("Lightning Bolt")(create_lightning_bolt)
    # CARD_REGISTRY.register("Giant Growth")(create_giant_growth)
    # CARD_REGISTRY.register("Divination")(create_divination)

    # print("Available cards:", CARD_REGISTRY.list_cards())
    # print()

    # # Create players
    # p1 = Player("Alice")
    # p2 = Player("Bob")

    # # Build decks using DeckBuilder
    # deck_builder = DeckBuilder(CARD_REGISTRY)

    # # Alice's Green deck
    # alice_decklist = [
    #     ("Forest", 12),
    #     ("Llanowar Elves", 4),
    #     ("Grizzly Bears", 4),
    # ]

    # # Bob's Red deck
    # bob_decklist = [
    #     ("Mountain", 12),
    #     ("Shock", 4),
    #     ("Lightning Bolt", 4),
    # ]

    # # Add cards to libraries
    # for card in deck_builder.build_deck(p1, alice_decklist):
    #     p1.library.add(card)

    # for card in deck_builder.build_deck(p2, bob_decklist):
    #     p2.library.add(card)

    # # Create and start game
    # game = Game(p1, p2)
    # game.start_game()

    # print("\n" + "="*60)
    # print("DECK BUILDING COMPLETE")
    # print("="*60)
    # print(f"\n{p1.name}'s deck: {len(p1.library)} cards")
    # print(f"{p2.name}'s deck: {len(p2.library)} cards")
    # print("\nTo load cards from files, use:")
    # print("  load_cards_from_directory('cards')")
    # print("  deck_builder.load_deck_from_file(player, 'deck.txt')")
