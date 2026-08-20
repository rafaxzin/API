import requests
import pprint
api_key = "a8951849144940198fb124825261908"
link_api = "http://api.weatherapi.com/v1/current.json"


parametros = {
    "key":api_key,
    "q":"Goiás",
    "lang":"pt"
}

resposta = requests.get(link_api,params=parametros)

print (resposta.status_code)
print(resposta.content)

if resposta.status_code == 200:
    dados_requisicao = resposta.json()
    pprint.pprint(dados_requisicao)

    if resposta.status_code == 200:
        dados_requisicao = resposta.json()
        temperatura = dados_requisicao["current"]["temp_c"]
        condicao = dados_requisicao["current"]["condition"]["text"]
        cidade = dados_requisicao["location"]["name"]
        umidade = dados_requisicao["current"]["humidity"]
        vento = dados_requisicao["current"]["wind_kph"]

        print("Cidade:",cidade)
        print("Temperatura:",temperatura, "°C")
        print("Condição:",cidade)
        print("Umidade:",umidade,"%")
        print("Vento:",vento,"km/h")
    else:
        print("Erroao consultar a API")    