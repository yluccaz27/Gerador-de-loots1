from enum import Enum
import argparse
import json

parse = argparse.ArgumentParser(description="Gerador de Loots")

#parse.add_argument("--qnt", type=int, help="Quantidade de itens")
parse.add_argument("--raridade", type=str, help="Raridade do Item")
parse.add_argument("--atributo", type=str, help="Atributo")
#parse.add_argument("--item", type=str, help="Item Gerado")
args = parse.parse_args()


class raridades(Enum):
        comum = "Comum"
        raro = "Raro"
        epico = "EPICO!"
        lendario = "LENDARIO!!!!"

class atributos(Enum):
    vampirismo = "Vampirismo Universal"
    congelamento = "Congelamento"
    queimadura = "Queimadura"

class Item:
    def __init__(self,nome, raridade,atributo):
        self.nome = nome
        self.raridade = raridade
        self.atributo = atributo

class Armor(Item):
    def __init__(self, capacete, peitoral, calca, bota, nome, raridade, atributo):
        super().__init__(nome,raridade,atributo)
        self.capacete = capacete
        self.peitoral = peitoral
        self.calca = calca
        self.bota = bota
    def __str__(self):
        return f"Nice! Aqui está seu loot! Nome do Item: {self.nome} | Raridade: {self.raridade.value} | e é um Capacete de: {self.capacete}"

class Weapon(Item):
    def __init__(self, nome, tipo, dano, raridade,atributo):
        super().__init__(nome, raridade,atributo)
        self.tipo = tipo
        self.dano = dano

    def __str__(self):
        return f"Legal, você recebeu a {self.nome}, uma arma do tipo {self.tipo}, Ela da {self.dano} de dano!\nA sua raridade é: {self.raridade.value} e Atributo: {self.atributo.value}"

raridade_escolhida = raridades[args.raridade]
atributo_escolhido = atributos[args.atributo]

espada = Weapon("Inverted Spear of Haeven", "Lanca", "300 de dano + 10% de dano baseado na vida atual do alvo", raridade_escolhida, atributo_escolhido)
armadura = Armor("Diamante",None,None,None, "Capacete de Pegasus", raridades.raro, atributo_escolhido)
print(espada)

loot = {
    "nome" : espada.nome,
    "tipo" : espada.tipo,
    "dano" : espada.dano,
    "raridade" : espada.raridade.value,
    "atributos" : espada.atributo.value
}

with open("loot.json", "w") as f:
    json.dump(loot, f)

#print(armadura)

'''
dano, nome, tipo, raridade, atributo
'''