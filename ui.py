import tkinter as tk
# from tkinter import *
from tkinter import ttk
from choice import CategoricalChoice, Choice, NumericalChoice, Result


class UI:
    pass

    def user_make_choice(self, choice: Choice, player: "Player") -> Result:
        raise NotImplementedError


class TextBasedUI(UI):
    def user_make_choice(self, choice: Choice, player: "Player") -> Result:
        print(f"Player {player}, make a choice:")
        if isinstance(choice, NumericalChoice):
            input_str = input("Choose X: ")
            try:
                result = int(input_str)
                print("result:", result)
                result_class = Result(choice, result)
                return result_class

            except Exception as e:
                print("Exception occured")
                print(e)
                print(input_str)
                raise ValueError()

        elif isinstance(choice, CategoricalChoice):
            for (i, option) in enumerate(choice.options):
                print(f'{i + 1} - {option.text}')
            input_str = input("Choose an option: ")
            try:
                result = int(input_str)
                if result < 1 or result > len(choice.options) + 1:
                    raise ValueError("Incorrect number selected")
                print(result)
                chosen_option = choice.options[result - 1]
                print("chosen_option", chosen_option, chosen_option.text)
                result_class = Result(choice, result)
                return result_class
            except Exception as e:
                print("Exception occured")
                print(e)
                print(input_str)
                raise ValueError("Couldn't parse inputs")

        else:
            raise ValueError("Incorrect subclass of Choice", choice)


class GameDisplay(UI):
    def __init__(self, game, master):
        self.game = game
        self.master = master
        master.title("Magic the Gathering Simulator")
        master.geometry("800x600")  # Set an initial window size

        # Data structure to hold items for each zone
        self.zones_data = [
            {"name": f"{game.players[1].name}'s Hand", "items": game.players[1].hand},
            {"name": f"{game.players[1].name}'s Battlefield", "items": game.players[1].battlefield},
            {"name": f"The Stack", "items": game.stack.items},
            {"name": f"{game.players[0].name}'s Battlefield", "items": game.players[0].battlefield},
            {"name": f"{game.players[0].name}'s Hand", "items": game.players[0].hand}
        ]

        self.zone_button_frames = []  # To store the frames where buttons will be placed

        # Create each zone
        for i, zone_info in enumerate(self.zones_data):
            self.create_zone(i, zone_info["name"], zone_info["items"])

        # --- Control Panel to add items (for demonstration purposes) ---
        control_frame_1 = tk.Frame(master, bd=2, relief="ridge", padx=10, pady=10)
        control_frame_1.pack(fill=tk.X, pady=(20, 10), padx=10)

        tk.Label(control_frame_1, text="Add New Item:", font=(
            "Arial", 10, "bold")).pack(side=tk.TOP, anchor=tk.W, pady=(0, 5))

        control_frame_2 = tk.Frame(master, bd=2, relief="ridge", padx=10, pady=10)
        control_frame_2.pack(fill=tk.X, pady=(20, 10), padx=10)

        tk.Label(control_frame_2, text="Select an Option:", font=(
            "Arial", 10, "bold")).pack(side=tk.TOP, anchor=tk.W, pady=(0, 5))

        # Zone selection
        tk.Label(control_frame_1, text="Select Zone:").pack(side=tk.LEFT, padx=5)
        self.zone_selection_combobox = ttk.Combobox(
            control_frame_1,
            values=[zone["name"] for zone in self.zones_data],
            state="readonly",
            width=20
        )
        self.zone_selection_combobox.set(self.zones_data[0]["name"])  # Default selection
        self.zone_selection_combobox.pack(side=tk.LEFT, padx=5)

        # Choice selection
        self.choice_label = tk.Label(control_frame_2, text="")
        self.choice_label.pack(side=tk.LEFT, padx=5)
        self.choices = []
        self.choice_selection_combobox = ttk.Combobox(
            control_frame_2,
            values=[self.choices],
            state="readonly",
            width=20
        )
        self.choice_selection_combobox.set("")
        self.choice_selection_combobox.pack(side=tk.LEFT, padx=5)

        # Choice Menu
        self.choice_button = tk.Button(control_frame_2, text="Choose", command=self.choose_selection)
        self.choice_button.pack(side=tk.LEFT, padx=5)

        # Item Entry
        tk.Label(control_frame_1, text="Item Name:").pack(side=tk.LEFT, padx=5)
        self.item_name_entry = tk.Entry(control_frame_1, width=30)
        self.item_name_entry.insert(0, "New Dynamic Item")  # Default text
        self.item_name_entry.pack(side=tk.LEFT, padx=5, expand=True, fill=tk.X)

        # Add button
        add_item_button = tk.Button(control_frame_1, text="Add Item", command=self.add_item_to_zone)
        add_item_button.pack(side=tk.LEFT, padx=5)

    # def create_zone(self, zone_index, zone_name, initial_items):
    #     """Creates a single zone with a label and an area for buttons."""
    #     # Main frame for the zone, expanding horizontally
    #     zone_container_frame = tk.Frame(self.master, bd=2, relief="groove", padx=10, pady=10)
    #     zone_container_frame.pack(fill=tk.X, expand=True, pady=5, padx=10)

    #     # Label for the zone
    #     label = tk.Label(zone_container_frame, text=zone_name, font=("Arial", 12, "bold"))
    #     label.pack(side=tk.TOP, anchor=tk.W, pady=(0, 5))

    #     # Frame to hold the buttons specifically, within the zone container
    #     button_frame = tk.Frame(zone_container_frame)
    #     button_frame.pack(fill=tk.X, expand=True)
    #     self.zone_button_frames.append(button_frame)  # Store this frame for later updates

    #     # Populate initial buttons
    #     self.update_zone_buttons(zone_index)

    def create_zone(self, zone_index, zone_name, initial_items):
        """Creates a single zone with a label and an area for horizontally scrollable buttons."""
        # --- Main frame for the zone ---
        zone_container_frame = tk.Frame(self.master, bd=2, relief="groove", padx=10, pady=10)
        zone_container_frame.pack(fill=tk.X, expand=True, pady=5, padx=10)

        # --- Label for the zone ---
        label = tk.Label(zone_container_frame, text=zone_name, font=("Arial", 12, "bold"))
        label.pack(side=tk.TOP, anchor=tk.W, pady=(0, 5))

        # --- Canvas + Scrollbar for horizontal scrolling ---
        canvas = tk.Canvas(zone_container_frame, height=80, highlightthickness=0)
        canvas.pack(side=tk.TOP, fill=tk.X, expand=True)

        h_scrollbar = tk.Scrollbar(zone_container_frame, orient=tk.HORIZONTAL, command=canvas.xview)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        canvas.configure(xscrollcommand=h_scrollbar.set)

        # --- Create inner frame for buttons inside the canvas ---
        button_frame = tk.Frame(canvas)
        canvas.create_window((0, 0), window=button_frame, anchor="nw")

        # --- Store for later updates ---
        self.zone_button_frames.append(button_frame)

        # --- Update scroll region whenever size changes ---
        def update_scroll_region(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        button_frame.bind("<Configure>", update_scroll_region)

        # --- Optional: mouse wheel horizontal scroll ---
        def on_mousewheel(event):
            canvas.xview_scroll(-1 * int(event.delta / 120), "units")

        canvas.bind("<Enter>", lambda e: canvas.bind_all("<MouseWheel>", on_mousewheel))
        canvas.bind("<Leave>", lambda e: canvas.unbind_all("<MouseWheel>"))

        # --- Populate initial buttons ---
        self.update_zone_buttons(zone_index)

    def update_zone_buttons(self, zone_index):
        """Clears existing buttons in a zone and recreates them based on current data."""
        button_frame = self.zone_button_frames[zone_index]

        # Clear all existing widgets (buttons) from the frame
        for widget in button_frame.winfo_children():
            widget.destroy()

        # Add buttons for each item in the zone's data
        for item_name in self.zones_data[zone_index]["items"]:
            button = tk.Button(
                button_frame,
                text=item_name,
                command=lambda name=item_name, z_idx=zone_index: self.on_button_click(name, z_idx)
            )
            button.pack(side=tk.LEFT, padx=5, pady=3)  # Arrange buttons horizontally

    def choose_selection(self):
        selected_choice_name = self.choice_selection_combobox.get()

        if not selected_choice_name:
            print("No selection made")

    def add_item_to_zone(self):
        """Adds a new item to the selected zone and updates its buttons."""
        selected_zone_name = self.zone_selection_combobox.get()
        new_item_name = self.item_name_entry.get().strip()

        if not selected_zone_name or not new_item_name:
            print("Please select a zone and enter an item name.")
            return

        # Find the index of the selected zone
        zone_index = -1
        for i, zone in enumerate(self.zones_data):
            if zone["name"] == selected_zone_name:
                zone_index = i
                break

        if zone_index != -1:
            self.zones_data[zone_index]["items"].append(new_item_name)
            self.update_zone_buttons(zone_index)
            self.item_name_entry.delete(0, tk.END)  # Clear the entry field
            self.item_name_entry.insert(0, "New Dynamic Item")  # Reset placeholder
        else:
            print(f"Error: Zone '{selected_zone_name}' not found.")

    def on_button_click(self, item_name, zone_index):
        """A simple callback function for when a button is clicked."""
        print(f"Button '{item_name}' in '{self.zones_data[zone_index]['name']}' clicked!")

    def update(self):
        for zone in range(len(self.zones_data)):
            self.update_zone_buttons(zone)

    def user_make_choice(self, choice: Choice, player: "Player") -> Result:
        print(f"Player {player}, make a choice:")
        if isinstance(choice, NumericalChoice):
            raise NotImplementedError("Numerical Choice not yet supported")
        elif isinstance(choice, CategoricalChoice):
            choices_str = []
            for (i, option) in enumerate(choice.options):
                choices_str.append(option.text)
                print(f'{i + 1} - {option.text}')

            choice_var = tk.StringVar(value="")

            def button_clicked():
                choice_var.set(self.choice_selection_combobox.get())

            self.choice_label.config(text=f"Choose an action {player.name}")
            self.choice_selection_combobox.set(choices_str[0])
            self.choice_selection_combobox.config(values=choices_str)
            self.choice_button.config(command=button_clicked)

            # This can also hang if the user closes the main window without selecting.
            # TODO: Prevent hang when master closes
            self.master.wait_variable(choice_var)
            input_str = choice_var.get()
            try:
                index_val = choices_str.index(input_str)
                print(index_val)
                # chosen_option = choice.options[index_val]
                # TODO: Fix this indexing it's getting atrocious
                result = Result(choice, index_val + 1)
                print(result)
                return result
            except Exception as e:
                print("Exception occured")
                print(e)
                print(input_str)
                raise ValueError("Couldn't parse inputs")
        else:
            raise ValueError("Incorrect subclass of Choice", choice)
