# In your main game file:

from game_engine import Player, Game, CARD_REGISTRY, DeckBuilder, load_cards_from_directory

# Load all cards from the cards directory
load_cards_from_directory('cards')

# Create players
player1 = Player("Alice")
player2 = Player("Bob")

# Create deck builder
deck_builder = DeckBuilder(CARD_REGISTRY)

# Build decks from files
for card in deck_builder.load_deck_from_file(player1, 'decks/green_stompy.txt'):
    player1.library.add(card)

for card in deck_builder.load_deck_from_file(player2, 'decks/red_burn.txt'):
    player2.library.add(card)

# Start game
game = Game(player1, player2)
