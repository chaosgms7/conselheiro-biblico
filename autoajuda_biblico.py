print("Conselhos de Jesus")

problemas_disponiveis = ["medo", "ansiedade", "tristeza", "raiva", "incerteza"]

print("Problemas disponíveis:", ", ".join(problemas_disponiveis))
print("Digite 'sair' para encerrar.\n")

while True:
    problema = input("Qual é o seu problema hoje? ").lower()

    if problema == "sair":
        print("Encerrando...")
        break

    encontrou = False

    if "medo" in problema:
        print("Isaías 41:10 - Não temas, porque eu sou contigo...")
        encontrou = True

    if "ansiedade" in problema:
        print("Filipenses 4:6 - Não andeis ansiosos por coisa alguma...")
        encontrou = True

    if "triste" in problema:
        print("Salmos 34:18 - Perto está o Senhor dos que tem coração quebrantado.")
        encontrou = True

    if "raiva" in problema:
        print("Efésios 4:26 - Irai-vos, mas não pequeis...")
        encontrou = True

    if "incerteza" in problema:
        print("Mateus 6:34 - Jesus admoesta: Não andeis ansiosos pelo dia de amanhã.")
        encontrou = True

    if not encontrou:
     print("Jeremias 29:11 - Porque eu sei os planos que tenho para você")