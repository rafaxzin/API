import requests

cep = "01001000"
link_api = f"https://viacep.com.br/ws/{cep}/json/"

resposta = requests.get(link_api)

print(resposta.status_code)
print(resposta.content)

dados = resposta.json()

print("CEP:",    dados ["cep"])
print("Rua:",    dados ["logradouro"])
print("Bairro:", dados ["bairro"])
print("Cidade:", dados ["localidade"])
print("Estado:", dados ["uf"])