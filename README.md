
# BuscaClima

## Identificação do aluno

- Nome: Julio Cesar Mendonça de Souza
- Matrícula: 01805833
- Instituição: UNINASSAU
- Disciplina: Back-End Frameworks

## Descrição do projeto

O BuscaClima é uma aplicação backend desenvolvida em Python com Flask para consultar informações meteorológicas de uma cidade.

O sistema utiliza a API Open-Meteo para localizar as coordenadas geográficas da cidade e consultar suas condições climáticas atuais.

## Tecnologias utilizadas

- Python 3.15.3
- Flask
- Requests
- Open-Meteo Geocoding API
- Open-Meteo Weather Forecast API

## Requisitos

- Windows 10 ou superior
- Python instalado
- Visual Studio Code (opcional)
- Git
- Conexão com a internet

## Instalação

Clone o repositório:

```bash
git clone https://github.com/Julinho001/buscaClima.git
cd buscaClima
```

Crie o ambiente virtual:

```bash
py -m venv .venv
```

Ative o ambiente:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Execução

Inicie o servidor:

```bash
python app.py
```

O backend estará disponível em:

http://127.0.0.1:5000

## Como utilizar

Endpoint:

POST /api/clima

Cabeçalho:

Content-Type: application/json

Corpo da requisição:

```json
{
  "cidade": "Recife"

}
### Exemplo de resposta esperada

A API retorna os dados meteorológicos consultados em tempo real na Open-Meteo. Os valores abaixo são apenas ilustrativos; a resposta real varia conforme a cidade e o horário da consulta.

```json
{
  "cidade": "Recife",
  "pais": "Brasil",
  "coordenadas": {
    "latitude": -8.05,
    "longitude": -34.9
  },
  "clima": {
    "temperatura": 29.5,
    "sensacao_termica": 32.1,
    "umidade_relativa": 75,
    "codigo_meteorologico": 2,
    "velocidade_vento": 18.4,
    "unidade_velocidade_vento": "km/h",
    "horario": "2026-12-17T10:00"
  }
}
```

**Observação:** os valores são fictícios e servem apenas para demonstrar o formato. A aplicação consulta dados reais da Open-Meteo.
```

## API externa

O projeto utiliza a Open-Meteo:

- https://open-meteo.com/
- https://open-meteo.com/en/docs/geocoding-api
- https://open-meteo.com/en/docs

É necessária conexão com a internet para consultar os serviços externos.

## Licença

Este projeto utiliza a licença MIT.
