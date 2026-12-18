from random import shuffle, choice, randint
from pathlib import Path

def search(list, item):
    """
    searching all the items in a list to find the index
    if not found returns a -1
    """
    for i in range(len(list)):
        if list[i] == item:
            return i
    return -1



class Player:
    def __init__(self, name :str, health :int, inventory :list,game :object):                                                                                                                                                                                                                                                                                                                                                                                                                                                   
        self.cash = None
        self.name = name
        self.health = health
        self.inventory = inventory
        self.bet = 0
        self.game = game
        
    def Item_use(self):
        """
        uses a item and passes it the effect
        """
        print("")
        if len(self.inventory) == 0:
            print(f"{self.name} has no items to use.")
            return
        print(f"{self.name}, you have the following items: {self.inventory}")
        choice = input("Do you want to use an item? (Yes/No): ").capitalize().strip()
        if choice == "Yes":
            item_choice = input("Which item do you want to use? (Enter the name of the item): ").capitalize().strip()
            if item_choice in self.inventory:
                self.inventory.remove(item_choice)
                print(f"{self.name} used {item_choice}.")
                # Implement item effects here
                self.game.item_effects(item_choice, self)
                self.Item_use()

            else:
                print(f"{item_choice} is not in your inventory.")
                self.Item_use()
        elif choice == "No":
            print(f"{self.name} chose not to use any items.")
            print("")
            return
        else:
            print("Invalid choice. Please enter 'Yes' or 'No'.")
            self.Item_use()
        print("")
    def Player_status(self):
        print(f"{self.name} has {self.health} health, with {self.bet} and the following items: \n{self.inventory}")

    def player_shot_choice(self):

        """
        the player gets to chocse who is going to be shot
        """

        print(f"{self.name}, it's your turn to shoot.")
        players = self.game.players
        print("Players in the game:")
        for i in range(len(players)):
            print(f"{i+1} : {players[i].name}")
        choice = input("Who do you want to shoot? (Enter the number corresponding to the player): ").strip()
        try:
            choice = int(choice) - 1  # Convert to zero-based index
            if choice < 0 or choice >= len(players):
                print("Invalid choice. Please try again.")
                return self.player_shot_choice()
            else:
                return players[choice]
        except ValueError:
            print("Invalid input. Please enter a number.")
            return self.player_shot_choice()


    def GetItems(self,number_items :int):
        """
        get the number of items into the inventory of the player 
        """
        if number_items <= 0:

            print(f"{self.name} did not receive any items.")
        elif number_items > 0:
            max_items = 6
            for _ in range(number_items):
                if len(self.inventory) < max_items:
                    self.inventory.append(choice(["Saw","Beer","Mirror","Adreniline","Cigarettes","Inverter","Cellphone"]))# 
                else:
                    print("You cannot carry more items.")
                    break

class gun():
    def __init__(self, game :object):
        """
        the weapon of the game allows for shooting different players
        has input data for different settings.

        game object takes the administrator of the 
        game as an input
        """
        self.ammo_list = []
        self.game = game
        self.double_damage = False
        self.live_count = 0
        self.blank_count = 0
        self.reload_amount = [0,6]
        
    def reload(self):
        """
            used for loading a mag with a random selection of blank and live shells
            as spesified in the settings
        """
        shell_count = randint(self.reload_amount[0],self.reload_amount[1])

        self.ammo_list = [choice(["Blank", "Live"]) for _ in range(shell_count)]
        self.ammo_list.append("Live")
        self.ammo_list.append("Blank")
        shuffle(self.ammo_list)
        self.live_count = 0
        self.blank_count = 0
        for shell in self.ammo_list:
            if shell == "Live":
                self.live_count += 1
            elif shell == "Blank":
                self.blank_count += 1
        print(f"Gun reloaded with {len(self.ammo_list)} shells: {self.live_count} live, {self.blank_count} blank")

    def fire(self, player :Player) -> Player:
        """
        allows the shooting of another player with the gun

        takes the current player (class). 
        returns player if shooting self and there is a blank
        """
        round = self.ammo_list.pop()
        if round == "Live":
            if self.double_damage:
                player.health -= 2
                self.double_damage = False
            else:
                player.health -= 1
            print(f"{player.name} has been shot! Health is now {player.health}")
            return None
        else:
            print(f"{player.name} is safe this round!")
            return player

    
    def round_sequence(self) -> None:
        """
        this function runs the turn order and will 
        turn off when no ammo is in the gun


        """
        next_player = 0
        current_player = self.game.players[next_player]
        while True:
            
            # checks for ammo to see if round can continue
            if len(self.ammo_list) == 0:
                print("No ammo left, please reload")
                return
            else:
                # displaying player stats
                print(f"\n{current_player.name}'s turn:")
                print("opponents status:")
                for player in self.game.players:
                    if player == current_player:
                        continue
                    print("")
                    player.Player_status()
                print("")
                print("status of current player:")
                # displaying the current player's status
                current_player.Player_status()

                # asking the current player if they want to use an item
                current_player.Item_use()
                print("")
                # asking the current player to choose who to shoot
                shot_player = current_player.player_shot_choice()

                # firing the gun at the chosen player
                blank_self = self.fire(shot_player)

                # cheking if the player can get a secound turn
                if blank_self != None:
                    if blank_self != current_player:
                        pass
                    else:
                        next_player -= 1

                # checking for players emlimination and win/loss conditions
                for player in self.game.players:
                    if player.health <= 0:
                        print(f"{player.name} has been eliminated!")
                        self.game.players.remove(player)
                if len(self.game.players) == 1:
                    print(f"{self.game.players[0].name} is the winner!")
                    return

            # incrementing the next player index and wrapping around if necessary for the next turn
            next_player += 1
            if next_player < len(self.game.players):
                pass
            else:
                next_player = 0
            current_player = self.game.players[next_player]

class Game:
    def __init__(self):
        self.gun = gun(self)
        player_count = int(input("Enter number of players: "))
        self.players = [Player(input("Enter name: "), 3, [], self) for _ in range(player_count)]
        self.text_files = {player.name: f"{player.name}_Secret_file.txt" for player in self.players}
        self.settings_dict = {
            "health": [2,4],
            "items": [3,6],
            "ammo_range": (0, 8),
            "starting_chips": 100




        }

    def settings(self):
        """
        this function allows for the changing of settings for the game


        """
        print(f"{'Game Settings':^30}")
        choice = input("Do you want to change the default settings? (entre help for options): ").capitalize().strip()
        match choice:
            case "Stop":
                print("starting the game")
                return
            case "Health":
                print(f"current health for each player is {self.settings_dict['health']}")
                health_choice = input("Enter starting health for each player (e.g. 3, 1-5, R): ").strip()
                if health_choice == "R":
                    self.settings_dict['health'] = [1, 5]
                elif "-" in health_choice:
                    min_health, max_health = map(int, health_choice.split("-"))
                    self.settings_dict['health'] = [min_health, max_health]
                elif health_choice.isdigit():
                    self.settings_dict['health'] = int(health_choice)
                else:
                    print("Invalid input. Please enter a number, a range (e.g. 1-5), or 'R' for random.")
                    return self.settings()
            case "Items":
                print(f"current number of items for each player is {self.settings_dict['items']}")
                items_choice = input("Enter number of items for each player (e.g. 3): ").strip()
                if items_choice == "R":
                    self.settings_dict['items'] = [1, 5]
                elif "-" in items_choice:
                    min_items, max_items = map(int, items_choice.split("-"))
                    self.settings_dict['items'] = [min_items, max_items]
                elif items_choice.isdigit():
                    self.settings_dict['items'] = [items_choice, items_choice]
                else:
                    print("Invalid input. Please enter a number, a range (e.g. 1-5), or 'R' for random.")
                    return self.settings()
            case "Ammo":
                print(f"current ammo range is {self.settings_dict['ammo_range']}")
                ammo_choice = input("Enter ammo range (e.g. 0-10): ").strip()
                if ammo_choice == "R":
                    self.settings_dict['ammo_range'] = [0, 10]
                elif "-" in ammo_choice:
                    min_ammo, max_ammo = map(int, ammo_choice.split("-"))
                    self.settings_dict['ammo_range'] = [min_ammo, max_ammo]
                else:
                    print("Invalid input. Please enter a number, a range (e.g. 0-8), or 'R' for random.")
                    return self.settings()

            case "Help":
                print("""
game settings:
- Stop: Start the game with the current settings.
- Help: Display this help message.
- Health: Change the starting health for each player.
- Items: Change the number of items each player receives at the start of the game.
- Ammo: change the range of ammo shells that can be generated when reloading the gun
- starting chips: change the starting chips for each player

R = means random number (e.g. random number of items between 1 and 5, random for health between 1 and 5)
1,2,5 = any of the number means only that number will be used for the setting (e.g. 3 means each player will start with 3 health)
1-3 = any of the numbers means a random number between the two numbers will be used for the setting (e.g. 1-3 means each player will start with a random number of health between 1 and 3)
""")

    def setup(self):
        print(f"{'Game Setup':^30}")
        self.gun.reload_amount = self.settings_dict["ammo_range"]
        for player in self.players:
            player.health = self.settings_dict['health'] if isinstance(self.settings_dict['health'], int) else randint(*self.settings_dict['health'])
            print(f"{player.name} has {player.health} health and the following items: {player.inventory}")

    def item_effects(self,item, player):
        """
        this section allows for the use of items
        and uses there effects
        """
        if item == "Saw":
            print(f"{player.name} used a Saw! shotgun does double damage for the next turn.")
            player.game.gun.double_damage = True
        elif item == "Beer":
            print(f"{player.name} drank Beer! one bullet will be removed from the gun.")
            removed_bullet = player.game.gun.ammo_list.pop()
            print(f"Gun now has {removed_bullet} shell popped.")
        elif item == "Cellphone":
            text_file_path = self.text_files[player.name]
            file = open(Path.home() / "Downloads" / text_file_path, "w")
            file.write(f"\n ")
            ammo = player.game.gun.ammo_list
            for _ in range(2):
                bullet_count = randint(0,len(ammo)-1)
                bullet = ammo[bullet_count]
                file.write(f"{(len(ammo))-bullet_count}: {bullet}\n")

            print(f"You've got mail")
            
            file.close()
        elif item == "Mirror":
            print(f"{player.name} used a Mirror! They can now see the next shot in chamber.")
            # need to implement a way to see the next shot in chamber
            next_shot = player.game.gun.ammo_list[-1]
            
            
            text_file_path = self.text_files[player.name]
            file = open(Path.home() / "Downloads" / text_file_path, "w")
            file.write(f"\n ")
            file.write(f"Next shot: {next_shot}\n")
            file.close()
        elif item == "Adreniline":
            print(f"{player.name} used Adreniline! They can take a item.")
            list_of_items = []
            for selected in self.players:
                if selected != player:
                    print(f"{selected.name} has the following items: {selected.inventory}")
                    for item in selected.inventory:
                        list_of_items.append(item)
            while True:
                choice = str(input(f"{player.name}, choose an item from the list above: ")).capitalize().strip()
                if choice in list_of_items:
                    player.inventory.append(choice)
                    return
                else:
                    print(f"{choice} is not a valid item. Please choose an item from the list above.")
        elif item == "Cigarettes":
            print(f"{player.name} smoked Cigarettes! They feel more alert and gain 1 health. {player.health+1}")
            player.health += 1
        elif item == "Inverter":
            print(f"{player.name} used an Inverter! They can swap the bullet.")
            #print(player.game.gun.ammo_list[-1]) # debugging line to show the current bullet before swapping
            player.game.gun.ammo_list[-1] = "Live" if player.game.gun.ammo_list[-1] == "Blank" else "Blank"
            #print(player.game.gun.ammo_list[-1]) # debugging line to show the current bullet after swapping
    
    def main(self):
        """
        setup for a new game and then runnes the rounds
        """

        print(f"{'New Game':^30}")
        self.setup()
        while True:
            
            print("\n--- New Round ---")

            # generating a random number of items for each player to receive
            
            item_count = randint(self.settings_dict["items"][0],self.settings_dict["items"][1])
            
            for player in self.players:

                # reciving items and displaying player status
                player.GetItems(item_count)
                player.Player_status()

            # reloading the gun and starting the round sequence
            self.gun.reload()
            print("\n--- Round Start ---")
            print("")
            self.gun.round_sequence()

            # checking if the game is over (only one player left)
            if len(self.players) <= 1:
                print("Game over!")
                print("")
                break


if __name__ == "__main__":
    game = Game()
    game.settings()
    #for player in game.players:
    #    player.cash = game.settings_dict["starting_chips"]
    #    print(f"you have {player.cash}")
    #
    #    bet = int(input("input how much you will bet"))
    #    if bet <= player.cash:
    #        player.bet = bet
    #        player.cash -= bet
    while True:
        
        game.main()
        play_again = input("Do you want to play again? (Yes/No): ").capitalize().strip()

        if play_again == "No":
            print("Thanks for playing!")
            break
        else:
            # Reset the game state for a new game
            continue
