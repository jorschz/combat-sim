class Entity:

    def __init__(self, name, hp, atk):
        # TBD: SPD, DEF and MP status
        self.name = name
        self.atk = atk
        self.hp = hp

    def attack(self, target):
        damage = self.atk
        target.hp = target.hp - damage

    # TBD: defence
    # TBD: Flee
    # TBD: Magic/Skill


player = Entity(name="hero", hp=20, atk=5)  # TBD: Save a "max hp" to show
enemy = Entity(name="Slime", hp=10, atk=1)
# TBD: More enemies


def battle_status(player, target):
    print(f"Player has {player.hp} HP and {player.atk} ATK")
    print(f"{target.name} has {target.hp} HP and {target.atk} ATK")


def battle_end(player, target):
    if player.hp <= 0:
        print(f"GAME OVER")
    if target.hp <= 0:
        print(f"The {target.name} is dead")


def player_turn(player, target):
    action = input("Choose an aciton\n")
    match action:
        # TBD: Status action to check stuff without ending the turn.
        case "attack":
            player.attack(target)
            print(
                f"You did {player.atk} damage on the enemy, the enemy has {target.hp}"
            )
        case _:
            print("wrong input")


def enemy_turn(player, target):
    target.attack(player)
    print(f"The enemy did {target.atk} damage, you have {player.hp}HP")


# TBD: Change to be possible multiple enemies
def combat(player, target):
    battle_status(player, target)
    # TBD: Who starts the turn based on SPD
    while True:
        player_turn(player, target)
        if enemy.hp <= 0:  # And if the input is wrong?
            break
        enemy_turn(target, player)  # The enemy just 20 to 0 me with 5 damage...?
        if player.hp <= 0:
            break
    battle_end(player, target)


combat(player, enemy)
