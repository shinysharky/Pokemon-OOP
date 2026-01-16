from elemente import ELEMENT_STAERKEN, ELEMENT_SCHWAECHEN

class Attacken:
    def __init__(self, attacke_name, attacke_schaden, attacke_element):
        self.attacke_name = attacke_name
        self.attacke_schaden = attacke_schaden
        self.attacke_element = attacke_element

    def berechne_schaden(self, pokemon_level, gegner_elemente: list):
        schaden = self.attacke_schaden * (1 + 0.1 * pokemon_level)
        for elem in gegner_elemente:
            if elem in ELEMENT_STAERKEN.get(self.attacke_element, []):
                schaden += 0.5
            elif elem in ELEMENT_SCHWAECHEN.get(self.attacke_element, []):
                schaden -= 0.5
        schaden = max(0, round(schaden))

        if schaden < 40:
            print("\n\033[34mDas war nicht effektiv...\033[0m")
        elif schaden >= 41 and schaden <= 80:
            print("\n\033[90mEin normaler Angriff\033[0m")
        elif schaden > 80:
            print("\n\033[31mDas war sehr effektiv!\033[0m")

        return schaden

    def __str__(self):
        return self.attacke_name



######################################################
# Debug
######################################################
debug = Attacken("Debug", 500, "Normal")

######################################################
# Drache
######################################################
kosmikkraft = Attacken("Kosmikkraft", 75, "Drache")
knirscher = Attacken("Knirscher", 80, "Drache")
gewissheit = Attacken("Gewissheit", 60, "Drache")
bisse = Attacken("Bisse", 60, "Drache")
windhose = Attacken("Windhose", 40, "Drache")
luftschnitt = Attacken("Luftschnitt", 75, "Drache")
drachenpuls = Attacken("Drachenpuls", 85, "Drache")
schattenstoss = Attacken("Schattenstoss", 40, "Drache")
feuerodem = Attacken("Feuerodem", 60, "Drache")
burde =Attacken("Bürde", 65, "Drache")

######################################################
#Fee
######################################################
sauselstimme = Attacken("Säuselstimme", 40, "Fee")
charme = Attacken("Charme", 70, "Fee")
diebeskuss = Attacken("Diebeskuss", 50, "Fee")
mondgewalt = Attacken("Mondgewalt", 95, "Fee")

######################################################
#Feuer
######################################################
flammenwurf = Attacken("Flammenwurf", 90, "Feuer")
flammenblitz = Attacken("Flammenblitz", 20, "Feuer")
feuerzahn = Attacken("Feuerzahn", 65, "Feuer")
blauflamme =Attacken("Blauflamme", 130, "Feuer")

######################################################
#Elektro
######################################################
donnerschock = Attacken("Donnerschock", 40, "Elektro")
turbotempo = Attacken("Turbotempo", 70, "Elektro")
donnerzahn = Attacken("Donnerzahn", 65, "Elektro")
funkensprung = Attacken("Funkensprung", 50, "Elektro")

######################################################
#Wasser
######################################################
aquawelle = Attacken("Aquwelle", 60, "Wasser")
whirlpool = Attacken("Wirrpool", 35, "Wasser")
taucher = Attacken("Taucher", 80, "Wasser")
kaskade = Attacken("Kaskade", 80, "Wasser")
lake =Attacken("Lake", 65, "Wasser")

######################################################
#Pflanze
######################################################
rasierblatt = Attacken("Rasierblatt", 55, "Pflanze")
zauberblatt = Attacken("Zauberblatt", 60, "Pflanze")
blattwerk = Attacken("Blattwerk", 40, "Pflanze")
pikser = Attacken("Pikser", 35, "Pflanze")

######################################################
#Eis
######################################################
eissturm = Attacken("Eissturm", 55, "Eis")
eissplitter = Attacken("Eissplitter", 40, "Eis")

######################################################
#Stahl
######################################################
sternenhieb = Attacken("Sternenhieb", 90, "Stahl")

######################################################
#Normal
######################################################
ruckzughieb = Attacken("Ruckzughieb", 40, "Normal")
rutenschlag = Attacken("Rutenschlag", 10, "Normal")
sternenschauer = Attacken("Sternenschauer", 60, "Normal")
bodycheck =Attacken("Bodycheck", 90, "Normal")
bezirzer = Attacken("Bezirzer", 60, "Normal")
risikotackle =Attacken("Risikotackle", 10, "Normal")
steinhagel = Attacken("Steinhagel", 75, "Normal")
kanone = Attacken("Kanone", 60, "Normal")
antikkraft =Attacken("Antikkraft", 60, "Normal")
tackle =Attacken("Tackle", 10, "Normal")
klaps =Attacken("Klaps", 40, "Normal")
widerhall = Attacken("Widerhall", 80, "Normal")
kratzer = Attacken("Kratzer", 40, "Normal")
kratzfurie =Attacken("Kratzfurie", 18, "Normal")
slam =Attacken("Slam", 80, "Normal")

######################################################
#Psycho
######################################################
konfusion = Attacken("Konfusion", 50, "Psycho")
psystrahl = Attacken("Psystrahl", 65, "Psycho")
seher = Attacken("Seher", 90, "Psycho")
psychoklinge = Attacken("Psychoklinge", 70, "Psycho")
psychokinese = Attacken("Psychokinese", 90, "Psycho")

######################################################
#Geist
######################################################
burde = Attacken("Bürde", 65, "Geist")
spukball = Attacken("Spukball", 80, "Geist")

######################################################
#Unlicht
######################################################
verhohner = Attacken("Verhöhner", 35, "Unlicht")
trugtane =Attacken("Trugträne", 80, "Unlicht")
standpauke =Attacken("Standpauke", 40, "Unlicht")
