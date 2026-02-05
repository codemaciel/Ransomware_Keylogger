from ast import Return
from cryptography.fernet import Fernet
import os   


def carregar_chave():
     return open("chave.key", "rb").read()  

def descriptografar_arquivo(arquivo, chave):
    fernet = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados_criptografados = file.read()
    dados_descriptografados = fernet.decrypt(dados_criptografados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)

def buscar_arquivos(diretorio):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome != "Descriptografar.py" and not nome.endswith(".key"):
                lista.append(caminho)
    return lista

def main():
    chave = carregar_chave()
    arquivos_para_descriptografar = buscar_arquivos(".")
    for arquivo in arquivos_para_descriptografar:
        descriptografar_arquivo(arquivo, chave)
    print("Descriptografia concluída com sucesso!")


if __name__ == "__main__":
    main()