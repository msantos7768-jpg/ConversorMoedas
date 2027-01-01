##Código original 
import requests
base = input("Digite a moeda base (ex: USD, EUR, BRL): ").strip().upper()
quote = input("Digite a moeda de cotação (ex: USD, EUR, BRL): ").strip().upper()
valor = input("Digite o valor a ser convertido: ").strip()

url = f"https://api.frankfurter.dev/v2/rate/{base}/{quote}"

resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    if isinstance(dados, dict) and "error" in dados:
        print("Erro na consulta:", dados["error"])
    else:
        date = dados["date"]
        rate = dados["rate"]
        print(f"Taxa de câmbio em {date}")
        print("=" * 5)
        print(f"1 {base} = {rate:.2f} {quote}")
        valorConvertido = float(valor) * float(rate) 
        print(f"Valor convertido: {float(valor):.1f} * {float(rate):.2f} = {valorConvertido:.2f} {quote}")
else:
    print("Erro ao consultar a API. Código de status:", resposta.status_code)