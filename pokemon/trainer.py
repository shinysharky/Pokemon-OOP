import random

def attacke_waehlen(pokemon):
    print(f"Wähle einen Angriff für {pokemon.display_name}:")
    for i, attacke in enumerate(pokemon.pokemon_attacken, start=1):
        print(f"{i}: {attacke.attacke_name}")

    while True:
        eingabe = input("-> ")
        if eingabe.isdigit():
            index = int(eingabe) - 1
            if 0 <= index < len(pokemon.pokemon_attacken):
                return pokemon.pokemon_attacken[index]
            else:
                print(f"Ungültige Zahl! Bitte 1 bis {len(pokemon.pokemon_attacken)} eingeben.")
        else:
            print("Bitte eine Zahl eingeben.")

def npc_wahl(pokemon):

    return random.choice(pokemon.pokemon_attacken)

class Trainer:
    def __init__(self, trainer_name: str, trainer_pokemons: list, is_user=False):
        if not isinstance(trainer_pokemons, list):
            raise TypeError("trainer_pokemons muss eine Liste sein")

        self.__trainer_name = trainer_name
        self.__trainer_pokemons = trainer_pokemons
        self.__aktives_pokemon = None
        self.__is_user = is_user

    def get_name(self):
        return self.__trainer_name

    def get_aktives_pokemon(self):
        return self.__aktives_pokemon

    def waehle_start_pokemon(self):
        if self.__is_user:
            print(f"\n{self.__trainer_name}, wähle dein Pokémon:")
            for i, pokemon in enumerate(self.__trainer_pokemons):
                print(f"{i + 1}: {pokemon.display_name}")
            while True:
                try:
                    wahl = int(input("-> ")) - 1
                    if 0 <= wahl < len(self.__trainer_pokemons):
                        self.__aktives_pokemon = self.__trainer_pokemons[wahl]
                        break
                    else:
                        print("Ungültige Auswahl.")
                except ValueError:
                    print("Bitte eine Zahl eingeben.")
        else:
            self.__aktives_pokemon = random.choice(self.__trainer_pokemons)
        print(f"{self.__trainer_name} wählt " f"\033[1m{self.__aktives_pokemon.display_name}\033[0m!")

    def trainer_angreifen(self, gegner_trainer):
        mein_pokemon = self.__aktives_pokemon
        gegner_pokemon = gegner_trainer.get_aktives_pokemon()

        if mein_pokemon is None or gegner_pokemon is None:
            return False
        if mein_pokemon._pokemon_kp <= 0:
            return False

        if self.__is_user:
            attacke = attacke_waehlen(mein_pokemon)
        else:
            attacke = npc_wahl(mein_pokemon)

        mein_pokemon.angreifen(attacke, gegner_pokemon)
        return True
