from cryptography.fernet import Fernet
import os

def load_key():
    return open("chave.key", "rb").read()

def decrypt(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
        dados_decriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_decriptografados)

def find_archives(diretorio):
    lista = []
    for raiz, _,arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransoware.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def main():

    chave = load_key()
    arquivos = find_archives("test_files")
    for arquivo in arquivos:
        decrypt(arquivo, chave)
    print("Descriptografado com sucesso!")

if __name__ == "__main__":
    main()