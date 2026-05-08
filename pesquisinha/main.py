import webbrowser
import urllib.parse

termo_pesquisa = input("Digite o nome do termo pesquisado: ")

termo_codificado = urllib.parse.quote(termo_pesquisa)

url = f"https://www.google.com/search?q={termo_codificado}"

webbrowser.open(url)

print(f"Pesquisando por: {termo_pesquisa}")