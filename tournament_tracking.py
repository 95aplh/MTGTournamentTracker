#import GUI libraries

import tkinter as tk
from tkinter import ttk, messagebox

#classes

class Player:
    def __init__(self, name, cell):
        self.name = name
        self.cell = cell
    
    def __str__(self):
        return f"{self.name} ({self.cell})"

class Tournament:
    def __init__(self, name, date, format):
        self.name = name
        self.date = date
        self.format = format

class Deck:
    def __init__(self, deck_name, commander, player, tournament):
        self.deck_name = deck_name
        self.commander = commander
        self.player = player
        self.tournament = tournament
    
    def __str__(self):
        return (
            f"Deck Name: {self.deck_name}\n"
            f"Commander: {self.commander}\n"
            f"Player: {self.player}\n"
            f"Tournament: {self.tournament.name} on {self.tournament.date} ({self.tournament.format})\n"
        )
#GUI

class TournamentTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Magic: The Gathering Tournament Tracker")
        self.root.geometry("800x600")

        self.players = []
        self.tournaments = []
        self.decks = []

        self.create_widgets()
    
    def create_widgets(self):
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both', expand=True)

        self.players_frame = ttk.Frame(self.notebook)
        self.tournaments_frame = ttk.Frame(self.notebook)
        self.decks_frame = ttk.Frame(self.notebook)
        self.view_decks_frame = ttk.Frame(self.notebook)

        self.notebook.add(self.players_frame, text="Players")
        self.notebook.add(self.tournaments_frame, text="Tournaments")
        self.notebook.add(self.decks_frame, text="Decks")
        self.notebook.add(self.view_decks_frame, text="View Decks")

        self.create_players_tab()
        self.create_tournaments_tab()
        self.create_decks_tab()
        self.create_view_decks_tab()
    
    #Players tab

    def create_players_tab(self):
        ttk.Label(self.players_frame, text="Player Name:").pack(pady=5)
        self.player_name_entry = ttk.Entry(self.players_frame, width=30)
        self.player_name_entry.pack(pady=5)
    
        ttk.Label(self.players_frame, text="Cell Phone:").pack(pady=5)
        self.player_cell_entry = ttk.Entry(self.players_frame, width=30)
        self.player_cell_entry.pack(pady=5)

        ttk.Button(
            self.players_frame,
            text="Add Player",
            command=self.add_player
        ).pack(pady=10)
    
    def add_player(self):
        name = self.player_name_entry.get().strip()
        cell = self.player_cell_entry.get().strip()

        if name == "" or cell == "":
            messagebox.showerror("Invalid input", "Enter both, a player name and cell phone number.")
            return
        
        player = Player(name, cell)
        self.players.append(player)

        self.player_name_entry.delete(0, tk.END)
        self.player_cell_entry.delete(0, tk.END)

        self.update_dropdowns()
        self.update_view_decks()

        messagebox.showinfo("Success", f"'{player}' added successfully!")
    
    #Tournaments tab

    def create_tournaments_tab(self):
        ttk.Label(self.tournaments_frame, text="Tournament Name:").pack(pady=5)
        self.tournament_name_entry = ttk.Entry(self.tournaments_frame, width=30)
        self.tournament_name_entry.pack(pady=5)

        ttk.Label(self.tournaments_frame, text="Tournament Date:").pack(pady=5)
        self.tournament_date_entry = ttk.Entry(self.tournaments_frame, width=30)
        self.tournament_date_entry.pack(pady=5)

        ttk.Label(self.tournaments_frame, text="Tournament Format:").pack(pady=5)
        self.tournament_format_entry = ttk.Entry(self.tournaments_frame, width=30)
        self.tournament_format_entry.pack(pady=5)

        ttk.Button(
            self.tournaments_frame,
            text="Add Tournament",
            command=self.add_tournament
        ).pack(pady=10)

    def add_tournament(self):
        name = self.tournament_name_entry.get().strip()
        date = self.tournament_date_entry.get().strip()
        tournament_type = self.tournament_format_entry.get().strip()

        if name == "" or date == "" or tournament_type == "":
            messagebox.showerror("Invalid input", "Enter a tournament name, date, and format.")
            return
        
        tournament = Tournament(name, date, tournament_type)
        self.tournaments.append(tournament)

        self.tournament_name_entry.delete(0, tk.END)
        self.tournament_date_entry.delete(0, tk.END)
        self.tournament_format_entry.delete(0, tk.END)

        self.update_dropdowns()
        self.update_view_decks()

        messagebox.showinfo("Success", f"'{tournament.name}' added successfully!")

    #Decks tab

    def create_decks_tab(self):
        ttk.Label(self.decks_frame, text="Deck Name:").pack(pady=5)
        self.deck_name_entry = ttk.Entry(self.decks_frame, width=30)
        self.deck_name_entry.pack(pady=5)

        ttk.Label(self.decks_frame, text="Commander:").pack(pady=5)
        self.commander_entry = ttk.Entry(self.decks_frame, width=30)
        self.commander_entry.pack(pady=5)

        ttk.Label(self.decks_frame, text="Player:").pack(pady=5)
        self.player_dropdown = ttk.Combobox(self.decks_frame, state="readonly", width=28)
        self.player_dropdown.pack(pady=5)

        ttk.Label(self.decks_frame, text="Tournament:").pack(pady=5)
        self.tournament_dropdown = ttk.Combobox(self.decks_frame, state="readonly", width=28)
        self.tournament_dropdown.pack(pady=5)

        ttk.Button(
            self.decks_frame,
            text="Add Deck",
            command=self.add_deck
        ).pack(pady=10)

    def add_deck(self):
        deck_name = self.deck_name_entry.get().strip()
        commander = self.commander_entry.get().strip()
        player_name = self.player_dropdown.get().strip()
        tournament_name = self.tournament_dropdown.get().strip()

        if deck_name == "":
            messagebox.showerror("Invalid input", "Enter a deck name.")
            return
        if commander == "":
            messagebox.showerror("Invalid input", "Enter a commander.")
            return
        if player_name == "":
            messagebox.showerror("Invalid input", "Select a player.")
            return
        if tournament_name == "":
            messagebox.showerror("Invalid input", "Select a tournament.")
            return
        
        selected_player = next(player for player in self.players if player.name == player_name)
        selected_tournament = next(tournament for tournament in self.tournaments if tournament.name == tournament_name)

        deck = Deck(deck_name, commander, selected_player, selected_tournament)
        self.decks.append(deck)

        self.deck_name_entry.delete(0, tk.END)
        self.commander_entry.delete(0, tk.END)
        self.player_dropdown.set("")
        self.tournament_dropdown.set("")

        self.update_view_decks()

        messagebox.showinfo("Success", f"'{deck.deck_name}' added successfully!")
    
    #View Decks tab

    def create_view_decks_tab(self):
        self.decks_text = tk.Text(self.view_decks_frame, height=30, width=80)
        self.decks_text.pack(pady=10)

        ttk.Button(
            self.view_decks_frame,
            text="Refresh Deck List",
            command=self.update_view_decks
        ).pack(pady=5)
    
    def update_view_decks(self):
        self.decks_text.delete(1.0, tk.END)

        self.decks_text.insert(tk.END, "Players:\n")

        if len(self.players) == 0:
            self.decks_text.insert(tk.END, "No players added yet.\n")
        else:
            for player in self.players:
                self.decks_text.insert(tk.END, f"{player}\n")
        
        self.decks_text.insert(tk.END, "\nTournaments:\n")
        
        if len(self.tournaments) == 0:
            self.decks_text.insert(tk.END, "No tournaments added yet.\n")
        else:
            for tournament in self.tournaments:
                self.decks_text.insert(tk.END, f"{tournament.name} - {tournament.date} - {tournament.format}\n")
        
        self.decks_text.insert(tk.END, "\nDecks:\n")

        if len(self.decks) == 0:
            self.decks_text.insert(tk.END, "No decks added yet.\n")
        else:
            for deck in self.decks:
                self.decks_text.insert(tk.END, f"{deck}\n")
    
    #Dropdown updates

    def update_dropdowns(self):
        player_names = [player.name for player in self.players]
        tournament_names = [tournament.name for tournament in self.tournaments]

        self.player_dropdown['values'] = player_names
        self.tournament_dropdown['values'] = tournament_names

#Main loop

if __name__ == "__main__":
    root = tk.Tk()
    app = TournamentTrackerApp(root)
    root.mainloop()