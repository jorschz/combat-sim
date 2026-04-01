class entity:

    def __init__(self, name, hp, atk):
        self.name = name
        self.atk = atk
        self.hp = hp

    def attack(self, target):
        damage = self.atk
        target.hp = target.hp - damage


player = entity(name="hero", hp=20, atk=5)
enemy = entity(name="Slime", hp=10, atk=2)


def combat(player, target):
    while player.hp > 0 and target.hp > 0:
        print(f"Player has {player.hp} HP and {player.atk} ATK")
        print(f"{target.name} has {target.hp} HP and {target.atk} ATK")
        action = input("Choose an aciton\n")
        match action:
            case "attack":
                player.attack(target)
                print(
                    f"You did {player.atk} damage on the enemy, he still has {target.hp} HP"
                )
            case _:
                print("wrong input")
        target.attack(player)
    print(f"The {target.name} is dead")


combat(player, enemy)
