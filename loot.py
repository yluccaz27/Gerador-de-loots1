import argparse

parse = argparse.ArgumentParser(description="Gerador de Loots")

parse.add_argument("--qnt", type=int, help="Quantidade de itens")
parse.add_argument("--raridade", type=str, help="Raridade do Item")
parse.add_argument("--atributo", type=str, help="Capacete")
parse.add_argument("--item", type=str, help="Item Gerado")
args = parse.parse_args()


print(f"Seu loot recebido é: {args.qnt} {args.item} de raridade {args.raridade} e atributos: {args.atributo}")