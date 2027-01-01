from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    resultado = None
    rate = None
    date = None
    erro = None
    base = None
    quote = None

    if request.method == "POST":

        base = request.form["base"].strip().upper()
        quote = request.form["quote"].strip().upper()
        valor = request.form["valor"].strip()

        url = f"https://api.frankfurter.dev/v2/rate/{base}/{quote}"

        try:
            resposta = requests.get(url, timeout=10)

            if resposta.status_code == 200:

                dados = resposta.json()

                if isinstance(dados, dict) and "error" in dados:
                    erro = dados["error"]

                else:
                    date = dados["date"]
                    rate = dados["rate"]

                    valorConvertido = float(valor) * float(rate)

                    resultado = round(valorConvertido, 2)

            else:
                erro = f"Erro na API: {resposta.status_code}"

        except requests.exceptions.RequestException:
            erro = "Não foi possível conectar à API."

        except ValueError:
            erro = "Informe um valor numérico válido."

    return render_template(
        "index.html",
        resultado=resultado,
        rate=rate,
        date=date,
        erro=erro,
        base=base,
        quote=quote
    )

if __name__ == "__main__":
    app.run(debug=True)