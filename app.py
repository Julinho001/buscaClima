
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


@app.route("/api/clima", methods=["POST"])
def consultar_clima():

    # Validar o JSON recebido
    if not request.is_json:
        return jsonify({
            "erro": "O corpo da requisição deve ser JSON."
        }), 400

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "JSON inválido ou ausente."
        }), 400

    cidade = dados.get("cidade")

    if not isinstance(cidade, str) or not cidade.strip():
        return jsonify({
            "erro": "Informe uma cidade válida."
        }), 400

    cidade = cidade.strip()

    try:
        # 1. Buscar as coordenadas da cidade
        geo_response = requests.get(
            GEOCODING_URL,
            params={
                "name": cidade,
                "count": 1,
                "language": "pt",
                "format": "json"
            },
            timeout=15
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if not isinstance(geo_data, dict):
            return jsonify({
                "erro": "Resposta inválida da geocodificação."
            }), 502

        resultados = geo_data.get("results", [])

        if not resultados:
            return jsonify({
                "erro": "Cidade não encontrada."
            }), 404

        local = resultados[0]

        latitude = local.get("latitude")
        longitude = local.get("longitude")
        nome = local.get("name")
        pais = local.get("country")

        if None in (latitude, longitude, nome, pais):
            return jsonify({
                "erro": "Dados de localização incompletos."
            }), 502

        # 2. Consultar o clima usando as coordenadas
        weather_response = requests.get(
            WEATHER_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "apparent_temperature,"
                    "relative_humidity_2m,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "temperature_unit": "celsius",
                "wind_speed_unit": "kmh",
                "timezone": "auto"
            },
            timeout=15
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        if not isinstance(weather_data, dict):
            return jsonify({
                "erro": "Resposta meteorológica inválida."
            }), 502

        clima = weather_data.get("current")

        if not isinstance(clima, dict):
            return jsonify({
                "erro": "Dados meteorológicos atuais indisponíveis."
            }), 502

        campos = [
            "temperature_2m",
            "apparent_temperature",
            "relative_humidity_2m",
            "weather_code",
            "wind_speed_10m",
            "time"
        ]

        if any(campo not in clima or clima[campo] is None
               for campo in campos):
            return jsonify({
                "erro": "A API não retornou todos os dados necessários."
            }), 502

        # 3. Organizar a resposta
        resposta = {
            "cidade": nome,
            "pais": pais,
            "coordenadas": {
                "latitude": latitude,
                "longitude": longitude
            },
            "clima": {
                "temperatura": clima["temperature_2m"],
                "unidade_temperatura": "°C",
                "sensacao_termica": clima["apparent_temperature"],
                "umidade_relativa": clima["relative_humidity_2m"],
                "unidade_umidade": "%",
                "codigo_meteorologico": clima["weather_code"],
                "velocidade_vento": clima["wind_speed_10m"],
                "unidade_velocidade_vento": "km/h",
                "horario": clima["time"]
            }
        }

        return jsonify(resposta), 200

    except requests.exceptions.Timeout:
        return jsonify({
            "erro": "Tempo limite excedido ao consultar a Open-Meteo."
        }), 504

    except requests.exceptions.RequestException:
        return jsonify({
            "erro": "Não foi possível acessar a Open-Meteo."
        }), 502

    except (ValueError, TypeError, KeyError):
        return jsonify({
            "erro": "Resposta inesperada recebida do serviço externo."
        }), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
