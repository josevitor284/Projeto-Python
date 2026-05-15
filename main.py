import os

# Arquivos usados para salvar os dados
ARQ_USUARIOS = "usuarios.txt"
ARQ_VIDEOS = "videos.txt"
ARQ_CURTIDAS = "curtidas.txt"
ARQ_FAVORITOS = "favoritos.txt"


# Cria os arquivos se eles ainda não existirem
for arquivo in [ARQ_USUARIOS, ARQ_VIDEOS, ARQ_CURTIDAS, ARQ_FAVORITOS]:
    if not os.path.exists(arquivo):
        open(arquivo, "w", encoding="utf-8").close()


# Coloca alguns vídeos iniciais, só na primeira vez
if os.path.getsize(ARQ_VIDEOS) == 0:
    with open(ARQ_VIDEOS, "w", encoding="utf-8") as arq:
        arq.write("1|Interestelar|Filme|Ficcao Cientifica|2014\n")
        arq.write("2|Stranger Things|Serie|Suspense|2016\n")
        arq.write("3|Divertida Mente|Filme|Animacao|2015\n")
        arq.write("4|The Last of Us|Serie|Drama|2023\n")


def pausa():
    input("\nAperte ENTER para continuar...")


def novo_id(nome_arquivo):
    maior = 0
    with open(nome_arquivo, "r", encoding="utf-8") as arq:
        for linha in arq:
            partes = linha.strip().split("|")
            if partes[0].isdigit():
                if int(partes[0]) > maior:
                    maior = int(partes[0])
    return maior + 1


def cadastrar():
    print("\n--- Cadastro ---")
    nome = input("Nome: ")
    email = input("Email: ")
    senha = input("Senha: ")

    with open(ARQ_USUARIOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) >= 3 and dados[2] == email:
                print("Esse email ja esta cadastrado.")
                return

    id_usuario = novo_id(ARQ_USUARIOS)

    with open(ARQ_USUARIOS, "a", encoding="utf-8") as arq:
        arq.write(f"{id_usuario}|{nome}|{email}|{senha}\n")

    print("Usuario cadastrado com sucesso!")


def login():
    print("\n--- Login ---")
    email = input("Email: ")
    senha = input("Senha: ")

    with open(ARQ_USUARIOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 4:
                if dados[2] == email and dados[3] == senha:
                    print("Login feito com sucesso!")
                    return dados[0], dados[1]

    print("Email ou senha incorretos.")
    return None, None


def listar_videos():
    print("\n--- Videos cadastrados ---")

    with open(ARQ_VIDEOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 5:
                id_video = dados[0]
                nome = dados[1]
                tipo = dados[2]
                genero = dados[3]
                ano = dados[4]
                curtidas = contar_curtidas(id_video)

                print(f"\nID: {id_video}")
                print(f"Nome: {nome}")
                print(f"Tipo: {tipo}")
                print(f"Genero: {genero}")
                print(f"Ano: {ano}")
                print(f"Curtidas: {curtidas}")


def buscar_video():
    print("\n--- Buscar video ---")
    busca = input("Digite o nome do video: ").lower()
    achou = False

    with open(ARQ_VIDEOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 5:
                if busca in dados[1].lower():
                    print(f"\nID: {dados[0]}")
                    print(f"Nome: {dados[1]}")
                    print(f"Tipo: {dados[2]}")
                    print(f"Genero: {dados[3]}")
                    print(f"Ano: {dados[4]}")
                    achou = True

    if not achou:
        print("Nenhum video encontrado.")


def contar_curtidas(id_video):
    total = 0

    with open(ARQ_CURTIDAS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 2 and dados[1] == id_video:
                total += 1

    return total


def curtir(id_usuario):
    listar_videos()
    id_video = input("\nDigite o ID do video para curtir: ")

    with open(ARQ_CURTIDAS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 2 and dados[0] == id_usuario and dados[1] == id_video:
                print("Voce ja curtiu esse video.")
                return

    with open(ARQ_CURTIDAS, "a", encoding="utf-8") as arq:
        arq.write(f"{id_usuario}|{id_video}\n")

    print("Video curtido!")


def descurtir(id_usuario):
    id_video = input("Digite o ID do video para descurtir: ")
    novas_linhas = []
    removeu = False

    with open(ARQ_CURTIDAS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 2 and dados[0] == id_usuario and dados[1] == id_video:
                removeu = True
            else:
                novas_linhas.append(linha)

    with open(ARQ_CURTIDAS, "w", encoding="utf-8") as arq:
        arq.writelines(novas_linhas)

    if removeu:
        print("Curtida removida.")
    else:
        print("Voce nao tinha curtido esse video.")


def adicionar_favorito(id_usuario):
    listar_videos()
    id_video = input("\nDigite o ID do video favorito: ")

    with open(ARQ_FAVORITOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 2 and dados[0] == id_usuario and dados[1] == id_video:
                print("Esse video ja esta nos favoritos.")
                return

    with open(ARQ_FAVORITOS, "a", encoding="utf-8") as arq:
        arq.write(f"{id_usuario}|{id_video}\n")

    print("Video adicionado aos favoritos!")


def remover_favorito(id_usuario):
    id_video = input("Digite o ID do video para remover dos favoritos: ")
    novas_linhas = []
    removeu = False

    with open(ARQ_FAVORITOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 2 and dados[0] == id_usuario and dados[1] == id_video:
                removeu = True
            else:
                novas_linhas.append(linha)

    with open(ARQ_FAVORITOS, "w", encoding="utf-8") as arq:
        arq.writelines(novas_linhas)

    if removeu:
        print("Favorito removido.")
    else:
        print("Esse video nao estava nos favoritos.")


def ver_favoritos(id_usuario):
    print("\n--- Meus favoritos ---")
    favoritos = []

    with open(ARQ_FAVORITOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 2 and dados[0] == id_usuario:
                favoritos.append(dados[1])

    if len(favoritos) == 0:
        print("Nenhum favorito cadastrado.")
        return

    with open(ARQ_VIDEOS, "r", encoding="utf-8") as arq:
        for linha in arq:
            dados = linha.strip().split("|")
            if len(dados) == 5 and dados[0] in favoritos:
                print(f"{dados[0]} - {dados[1]} ({dados[2]})")


def menu_usuario(id_usuario, nome_usuario):
    opcao = ""

    while opcao != "0":
        print("\n============================")
        print("FEItv - Menu do usuario")
        print("Usuario:", nome_usuario)
        print("============================")
        print("1 - Listar videos")
        print("2 - Buscar video")
        print("3 - Curtir video")
        print("4 - Descurtir video")
        print("5 - Adicionar favorito")
        print("6 - Remover favorito")
        print("7 - Ver favoritos")
        print("0 - Sair da conta")

        opcao = input("Escolha: ")

        if opcao == "1":
            listar_videos()
            pausa()
        elif opcao == "2":
            buscar_video()
            pausa()
        elif opcao == "3":
            curtir(id_usuario)
            pausa()
        elif opcao == "4":
            descurtir(id_usuario)
            pausa()
        elif opcao == "5":
            adicionar_favorito(id_usuario)
            pausa()
        elif opcao == "6":
            remover_favorito(id_usuario)
            pausa()
        elif opcao == "7":
            ver_favoritos(id_usuario)
            pausa()
        elif opcao == "0":
            print("Saindo da conta...")
        else:
            print("Opcao invalida.")


opcao = ""

while opcao != "0":
    print("\n============================")
    print("          FEItv")
    print("============================")
    print("1 - Cadastrar usuario")
    print("2 - Login")
    print("3 - Listar videos")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()
        pausa()
    elif opcao == "2":
        id_usuario, nome_usuario = login()
        if id_usuario != None:
            menu_usuario(id_usuario, nome_usuario)
    elif opcao == "3":
        listar_videos()
        pausa()
    elif opcao == "0":
        print("Programa encerrado.")
    else:
        print("Opcao invalida.")
