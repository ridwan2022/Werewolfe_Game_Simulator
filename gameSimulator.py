import random

player_file = open("players.txt", "w")

player_file.write("Sumaya\n")
player_file.write("Azaidda\n")
player_file.write("Dipto\n")
player_file.write("fahim_faysal\n")
player_file.write("ornisha\n")
player_file.write("tanvir\n")
player_file.write("eifa\n")
player_file.write("shauun\n")
player_file.write("baivabSir\n")

player_file.close()

print("village players created successfully!")

class Player:

    def __init__(self, name):
        self.name = name
        self.role = "Villager"
        self.alive = True

    def assign_role(self, role):
        self.role = role

    def eliminate(self):
        self.alive = False

    def show_info(self):

        status = "Alive"

        if self.alive == False:
            status = "Dead"

        print(self.name, "-", self.role, "-", status)

class Game:

    def __init__(self):
        self.players = []
        self.round_number = 1
        self.winner = ""

    # Load players from file
    def load_players(self, filename):

        file = open(filename, "r")

        for line in file:
            name = line.strip()

            if name != "":
                player = Player(name)
                self.players.append(player)

        file.close()

    def assign_werewolves(self):

        werewolves = random.sample(self.players, 2)

        for player in werewolves:
            player.assign_role("Werewolf")

    # Night phase
    def night_phase(self):

        print("\n NIGHT PHASE")

        alive_villagers = []
        alive_werewolf = []
        
        for player in self.players:
            if player.alive and player.role == "Villager":
                alive_villagers.append(player)
            if player.alive and player.role == "Werewolf":
                alive_werewolf.append(player)
                
        if random.random()<0.8:#here is more possibility that villagers cant defend himself
            if len(alive_villagers) > 0:

                victim = random.choice(alive_villagers)
                #after attack villager can be saved.
                # i mean not direct dead but he can be healed.
                #healing probability is 20% and he would die after attack that probability is 20%
                if random.random()<0.7:
                    victim.eliminate()
                    print(victim.name, "was eliminated by 🐺!")
                else:
                    print(f"{victim.name} was attacked by 🐺. But {victim.name} was healed and not dead.")
        else:
            if len(alive_werewolf)>0 and len(alive_villagers)>0:
                fightback = random.choice(alive_villagers)
                victim = random.choice(alive_werewolf)
                victim.eliminate()
                print(f"{fightback.name} was attacked. But managed to fight back and killed the werewolfe {victim.name}")

    # Day phase
    def day_phase(self):

        print("\nDAY PHASE")

        alive_players = []

        for player in self.players:
            if player.alive:
                alive_players.append(player)
                
        if random.random()<0.8:
            
            eliminated_player = random.choice(alive_players)
            if len(alive_players) > 1:
                eliminated_player.eliminate()

            print(eliminated_player.name, "was voted out!")
        else:
            print("No player is voted out due to heavy rain")

    def check_winner(self):

        villagers = []
        werewolves = []

        for player in self.players:

            if player.alive:

                if player.role == "Werewolf":
                    werewolves.append(player)
                else:
                    villagers.append(player)

        # Villagers win
        if len(werewolves) == 0:
            self.winner = "Villagers"
            return True

        # Werewolves win
        if len(werewolves) >= len(villagers):
            self.winner = "Werewolves"
            return True

        return False

    # Display alive players
    def display_players(self):

        print("\nAlive Players:")

        for player in self.players:
            if player.alive:
                print(player.name)

    # Save result to file
    def save_result(self):

        file = open("game_result.txt", "w")

        file.write("Werewolf Game Result\n")
        file.write("Winner: " + self.winner + "\n\n")

        file.write("Final Player Status:\n")

        for player in self.players:

            status = "Alive"

            if player.alive == False:
                status = "Dead"

            line = player.name + " - " + player.role + " - " + status + "\n"

            file.write(line)

        file.close()

        print("\nGame result saved in game_result.txt")

    # Main game loop
    def start_game(self):

        print("Warewolf Game Started")

        self.assign_werewolves()

        while True:

            print("\n")
            print("ROUND", self.round_number)
            print(" ")

            self.display_players()

            self.night_phase()

            if self.check_winner():
                break

            self.day_phase()

            if self.check_winner():
                break

            self.round_number += 1

        print("\n GAME OVER ")
        print("Winner:", self.winner)

        self.save_result()


# Create game object
my_game = Game()

# Load players from file
my_game.load_players("players.txt")

# Start simulation
my_game.start_game()

print("\n FINAL PLAYER DETAILS")

for player in my_game.players:
    player.show_info()


file = open("game_result.txt", "r")

content = file.read()
print("\n Game info from file:")
print(content)

file.close()