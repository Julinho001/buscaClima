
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
```

## API externa

O projeto utiliza a Open-Meteo:

- https://open-meteo.com/
- https://open-meteo.com/en/docs/geocoding-api
- https://open-meteo.com/en/docs

É necessária conexão com a internet para consultar os serviços externos.

## Licença

Este projeto utiliza a licença MIT.
