import json
from trainer import Trainer
from pokemon import (
    Jirachi, Reshiram, Rayquaza, Raikou, Traunfugil, Cresselia,
    Glaziola, Seemops, Blitza, Feelinara, Pummeluff, Flamara, Vulnona,
    Giratina, Wiesor, Folipurba, Bauz, Psiana, Mewtu, Mew, Simsala,Nachtara, Sniebel, Aquana, Goldini, Garados)

POKEMON_KLASSEN = {
    "Jirachi": Jirachi,
    "Reshiram": Reshiram,
    "Rayquaza": Rayquaza,
    "Raikou": Raikou,
    "Traunfugil": Traunfugil,
    "Cresselia": Cresselia,
    "Glaziola": Glaziola,
    "Seemops": Seemops,
    "Blitza": Blitza,
    "Feelinara": Feelinara,
    "Pummeluff": Pummeluff,
    "Flamara": Flamara,
    "Vulnona": Vulnona,
    "Giratina": Giratina,
    "Wiesor": Wiesor,
    "Folipurba": Folipurba,
    "Bauz": Bauz,
    "Psiana": Psiana,
    "Mewtu": Mewtu,
    "Mew": Mew,
    "Simsala": Simsala,
    "Nachtara": Nachtara,
    "Sniebel": Sniebel,
    "Aquana": Aquana,
    "Goldini": Goldini,
    "Garados": Garados
}

def lade_json(dateiname:str) -> list:
    with open(dateiname, "r", encoding="utf-8") as f:
        daten = json.load(f)

    trainer_liste = []

    for trainer_daten in daten["trainers"]:
        pokemon_objekte = []

        for p in trainer_daten["pokemons"]:
            art = p["art"]
            name = p["name"]
            level = p["level"]
            ep = p.get["ep", 0]

            if art not in POKEMON_KLASSEN:
                raise ValueError(f"Unbekannte Art: {art}")

            pokemon_klasse = POKEMON_KLASSEN[art]
            pokemon = pokemon_klasse(level = level, name = name, ep = ep)
            pokemon_objekte.append(pokemon)

        trainer = Trainer(
            trainer_name = trainer_daten["name"],
            trainer_pokemons= pokemon_objekte,
            is_user=trainer_daten("is_user", False)
        )
        trainer_liste.append(trainer)
    return trainer_liste

def save_trainers(filename: str, trainer_liste: list):
    data = {"trainers": []}
    for trainer in trainer_liste:
        trainer_data = {
            "name": trainer.get_name(),
            "is_user": getattr(trainer, "_Trainer__is_user", False),
            "pokemons": []
        }
        for p in getattr(trainer, "_Trainer__trainer_pokemons", []):
            trainer_data["pokemons"].append({
                "klasse": type(p).__name__,
                "name": p.pokemon_name,
                "level": p.pokemon_level,
                "ep": getattr(p, "ep", 0)
            })
        data["trainers"].append(trainer_data)
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def update_pokemon(filename: str, trainer_name: str, pokemon_name: str, ep_gain: int):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
    for t in data["trainers"]:
        if t["name"] == trainer_name:
            for p in t["pokemons"]:
                if p["name"] == pokemon_name:
                    p["ep"] = p.get["ep", 0] + ep_gain

                    while p["ep"] >= p["level"] * 100:
                        p["ep"] -= p["level"] * 100
                        p["level"] += 1
                        print(f"{p['name']} ist jetzt Level {p['level']}!")
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
