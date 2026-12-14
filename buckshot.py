import random


# variables
constant = True
Round = 1
game_had = 0
Turn_order = random.randint(1,2)
game_status = "New"


def Load_mag():
    
    # setup for while loop
    i = 0
    Mag = []
    Pos_shell = ["Live","Blank"]
    Blank_num = 0
    Live_num = 0
    
    Mag_Size = random.randint(2,8)
    while i in range(0,Mag_Size):
        i = i + 1
        New_shell = random.choice(Pos_shell)# add more "Blank" to ballance
        if New_shell == "Live":
            Live_num = Live_num + 1
        elif New_shell == "Blank":
            Blank_num = Blank_num + 1
            
        Mag.append(New_shell)
    Mag.insert(Mag_Size,"Empty")
        
    # printing because can send multiple back through return func 
    print("the size of the line is ",Mag_Size)
    print("the number of Live bullets are ", Live_num)
    print("the number of Blank bullets are ", Blank_num)
    return Mag

# end definition
Hp = random.randint(2,6)

class Person():
    def __init__(self,Hp,):
        #whiteboard 
        self.Hp = Hp
        self.username = str(input("input your username"))
        
        # items
        Item_list = ["Saw","Beer","Mirror","Adreniline","Cigarettes","Inverter"]
        N_item_num = random.randint(1,4)
        o = 0
        self.items = []
        while o in range(0,N_item_num):
            New_item = random.choice(Item_list)
            self.items.append(New_item)
            print("you get",New_item)
            o = o + 1
        
        #blackboraded
        self.Item_list = Item_list
    def New_items(self,items):
        Item_list = ["Saw","Beer","Mirror","Adreniline","Cigarettes","Inverter"]
        N_item_num = random.randint(1,4)
        o = 0
        self.items = []
        Length=len[items]
        for i in range(0,Length):
            next_item = items[i]
            self.items.append(next_item)
        while o in range(0,N_item_num):
            New_item = random.choice(Item_list)
            self.items.append(New_item)
            o = o + 1
        return 

class Game:
    def __init__(self,game):
        #whiteboard
        
        
        self.game = game
        #blackboard
        #for multiplying the stats of the player
        self.stat_bous = game
    
    def player_turn(self,items,A_hp,O_hp,Mag,items_2):
        constant = True
        turn_up = True
        Mag_size = len(Mag)
        while turn_up == True:
            turn_up = False
            player_choice = str(input("input sho for shoot and use for use an item "))
            damage_boast = 1
            while player_choice == "use":
                length_list_items=len(items)
                length_list_items = length_list_items - 1
                Chosen_item = str(input("which item would you like to use "))
                
                #todo make an if statement telling finding the functunality of the items
                if Chosen_item == "Dev_Godmode_toolkit":
                    #for Dev use only
                    n = -1
                    while items[n] != "Dev_Godmode_toolkit":
                        n = n + 1
                        # making it impossible to use if not inn equitment
                    if items[n] == "Dev_Godmode_toolkit":
                        while constant == True:
                            print("you used Devmode")
                            Chosen_item = str(input("chocse a use "))
                            if Chosen_item == "Hp":
                                Hp_add = int(input("input health increase "))
                                A_hp = A_hp + Hp_add
                            elif Chosen_item == "New_shell":
                                shell = str(input("input a shell "))
                                Mag.insert(0,shell)
                                Mag_size = Mag_size + 1
                            elif Chosen_item == "Del_shell":
                                shell = int(input("input a shell "))
                                del Mag[shell]
                                Mag_size = Mag_size - 1
                            elif Chosen_item == "Add_item":
                                add_item = str(input("input a new item "))
                                items.append(add_item)
                            elif Chosen_item == "END":
                                constant = False
                        
                    else:
                        print("there is no ##Dev_Godmode_toolkit##")
                        print()
                elif Chosen_item == "Saw":
                    #saw doubles damage after use
                    
                    #this if statement stops player from using
                    #items that they don't have
                    n = 0
                    while items[n] != "Saw":
                        n = n + 1
                    if items[n] == "Saw":
                        damage_boast = 2
                        print("you used A Saw ")
                        length = items.index("Saw")
                        del items[length]
                    else:
                        print("there is no saw to use")
                        print()
                elif Chosen_item == "Beer" or Chosen_item == "beer" or Chosen_item == "Bee":
                    #Beer ejectes the next shell
                    n = -1
                    while items[n] != "Beer":
                        n = n + 1
                    if items[n] == "Beer":
                        shell_ejected = Mag[0]
                        del Mag[0]
                        print(shell_ejected,"shell has been ejected")
                        length = items.index("Beer")
                        del items[length]
                    else:
                        print("there is no Beer to use")
                        print()
                elif Chosen_item == "Mirror" or Chosen_item == "Mir":
                    #Mirror allows players to see what is next shell
                    n = -1
                    while items[n] != "Mirror":
                        n = n + 1
                    if items[n] == "Mirror":
                        print()
                        print("the mirror shows you a",Mag[0])
                        length = items.index("Mirror")
                        del items[length]
                    else:
                        print("there is no Beer to use")
                        print()
                    
                elif Chosen_item == "Adreniline":
                    #Adreniline allows for player to steal one item
                    n = 0
                    while items[n] != "Adreniline" or Chosen_item == "Adr":
                        n = n + 1
                    if items[n] == "Adreniline":
                        Total_items = item_3 + item_4
                        print("the adreniline allows you to take another item",Total_items)
                        add_item = str(input("input the item you want to take "))
                        i = -1
                        while Total_items[i] != add_item:
                            i = i + 1
                        if Total_items[i] == add_item:
                            items.append(add_item)
                        length = items.index("Adreniline")
                        len_ = Total_items.index(add_item)
                        del Total_items[len_]
                        del items[length]
                    else:
                        print("there is no Adreniline to use")
                        print()
                    # Adreniline needs some   
                        
                elif Chosen_item == "Cigarettes" or Chosen_item == "Cig":
                    # Cigarettes gives 1 Hp back
                    n = -1
                    while items[n] != "Cigarettes":
                        n = n + 1
                    if items[n] == "Cigarettes":
                        A_hp = A_hp + 1
                        print("you have a smoke",A_hp,"Hp")
                        length = items.index("Cigarettes")
                        del items[length]
                    else:
                        print("there is no Cigrettes to use")
                        print()
                elif Chosen_item == "Inverter" or Chosen_item == "Inv":
                    n = -1
                    while items[n] != "Inverter":
                        n = n + 1
                    if items[n] == "Inverter":
                        check = Mag[0]
                        if check == "Live":
                            del Mag[0]
                            Mag.insert(0,"Blank")
                        elif check == "Blank":
                            del Mag[0]
                            Mag.insert(0,"Live")
                        length = items.index("Inverter")
                        del items[length]
                        print("inverter swaped polarity")
                    else:
                        print("there is no Inverters to use")
                        print()
                else:
                    print("I don't understand")
                print(items)
                player_choice = str(input("input sho for shoot and use for use an item "))
            
            #shooting section
            
            while player_choice == "sho":
                
                player_choice = str(input("input self or opponent "))
                Mag_size = Mag_size - 1
                if player_choice == "opponent":
                    if Mag[0] == "Live":
                        # Live- op is dealing damge to no active player
                        O_hp = O_hp - (1 * damage_boast)
                        del Mag[0]
                        print("Live")
                        print()
                        print("oponents health is at",O_hp)
                    elif Mag[0] == "Blank":
                        # Blank- op does nothing
                        del Mag[0]
                        print("Blank")
                        print()
                        print("oponents health is at",O_hp)
                    elif Mag[0] == "Empty":
                        print("theres nothing left")
                        turn_up = False
                elif player_choice == "self":
                    if Mag[0] == "Live":
                        #Live-self take health off of active players
                        A_hp = A_hp - (1 * damage_boast)
                        del Mag[0]
                        print("Live")
                        print()
                        print("your health is at",A_hp)
                    elif Mag[0] == "Blank":
                        #blank-self gives active player an additional turn
                        turn_up = True
                        del Mag[0]
                        print("Blank")
                        print()
                        print("your health is at",A_hp)
                    elif Mag[0] == "Empty":
                        print("there's nothing left")
                        turn_up = False
                elif player_choice == "Pass":
                    print()
                    print("your health is at",A_hp)
            
        return [items,A_hp,O_hp,Mag,items_2]
            
# setting who is going next need to move it
num_players = int(input("input the number of players 2-6"))
number_games = int(input("input the number of games "))
while number_games > game_had:
    game_had = game_had + 1
    if Turn_order == 1:
        Turn_order = 2
    elif Turn_order == 2:
        Turn_order = 1     
    game = game_had
    #seting players 
    if num_players >= 2:
        P1 = Person(Hp)
        P2 = Person(Hp)
    if num_players >= 3:
        P3 = Person(Hp)
    if num_players >= 4:
        P4 = Person(Hp)
    if num_players >= 5:
        P5 = Person(Hp)
    if num_players >= 6:
        P6 = Person(Hp)
    #
    game_status = "New"
    while game_status == "New":
        G1 = Game(game)
        if G1.game >= 2:
            
            P1.New_items()
            P2.New_items()
        print("Round", G1.game)
        print()
        print(P1.username)
        print("your hp had",P1.Hp)
        print("your items",P1.items)
        print()
        print()
        print(P2.username)
        print("your hp had",P2.Hp)
        print("your items",P2.items)
        print()
        # adding additional player
        if num_players >= 3:
            print(P3.username)
            P3.New_items()
            print("your hp had",P3.Hp)
            print("your items",P3.items)
            print()
            print()
        if num_players >= 4:
            print(P4.username)
            P4.New_items()
            print("your hp had",P4.Hp)
            print("your items",P4.items)
            print()
            print()
        if num_players >= 5:
            print(P5.username)
            P5.New_items()
            print("your hp had",P5.Hp)
            print("your items",P5.items)
            print()
            print()
        if num_players >= 6:
            print(P6.username)
            P6.New_items()
            print("your hp had",P6.Hp)
            print("your items",P6.items)
            print()
            print()
        Mag = Load_mag()
        if number_games == 999:
            print(Mag)
            P1.items.append("Dev_Godmode_toolkit")
            P2.items.append("Dev_Godmode_toolkit")
        game_status = "continue"
        print()
        while game_status == "continue":
            if Turn_order == 1:
                print("Player 2")
                print("health", P2.Hp)
                print(P2.items)
                returning=G1.player_turn(Mag,P1.Hp,P2.Hp,P2.items,P1.items,)
                P2.items = returning[0]
                P2.Hp = returning[1]
                P1.Hp = returning[2]
                Mag = returning[3]
                P1.items = returning[4]
                print()
                Turn_order = 2
            elif Turn_order == 2:
                print("Player 1")
                print("health", P1.Hp)
                print(P1.items)
                #reader
                returning=G1.player_turn(P1.items,P1.Hp,P2.Hp,Mag,P2.items)
                P1.items = returning[0]
                P1.Hp = returning[1]
                P2.Hp = returning[2]
                Mag = returning[3]
                P2.items = returning[4]
                
                print()
                Turn_order = 1
            # used for setting if to end game
            if P1.Hp <= 0 or P2.Hp <= 0:
                game_status = "End"
            elif Mag == ["Empty"]:
                game_status = "New"
            else:
                game_status = "continue"
            
    
    print()
    #just bit for testing perposes
    if number_games == 999:
        print(returning)
    


