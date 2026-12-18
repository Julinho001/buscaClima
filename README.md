
# BuscaClima

## Tecnologias e versões utilizadas

- **Linguagem:** Python 3.15.3
- **Framework:** Flask 3.1.3
- **Biblioteca para requisições HTTP:** Requests 2.34.2
- **Gerenciador de pacotes:** pip
- **Controle de versão:** Git 2.51.1
- **Editor utilizado:** Visual Studio Code
- **Sistema operacional utilizado no desenvolvimento:** Windows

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

## Como executar o projeto

### 1. Pré-requisitos

- Python 3.15.3 instalado.
- Git instalado.
- Conexão com a internet.

### 2. Clonar o repositório

Abra o terminal e execute:

git clone https://github.com/Julinho001/buscaClima.git

Entre na pasta:

cd buscaClima

### 3. Criar ambiente virtual

python -m venv .venv

### 4. Ativar o ambiente virtual

No Windows:

.venv\Scripts\activate

### 5. Instalar as dependências

pip install -r requirements.txt

### 6. Iniciar a aplicação

python app.py

### 7. Endereço da API

Após iniciar, a API estará disponível em:

http://127.0.0.1:5000

O endpoint para consulta do clima é:

POST http://127.0.0.1:5000/api/clima

## Exemplo de requisição

**Método:** POST

**URL:** http://127.0.0.1:5000/api/clima

**Cabeçalho:**

Content-Type: application/json

**Corpo da requisição (JSON):**

{
  "cidade": "Recife"
}


## Exemplo de resposta

A resposta abaixo é ilustrativa. Os valores reais dependem da consulta realizada:

{
  "cidade": "Recife",
  "pais": "Brasil",
  "coordenadas": {
    "latitude": -8.05389,
    "longitude": -34.88111
  },
  "clima": {
    "temperatura": 27.4,
    "sensacao_termica": 31.9,
    "umidade_relativa": 81,
    "codigo_meteorologico": 51,
    "velocidade_vento": 10.3,
    "unidade_temperatura": "°C",
    "unidade_umidade": "%",
    "unidade_velocidade_vento": "km/h",
    "horario": "2026-12-17T23:00"
  }
}
## APIs externas utilizadas

O projeto utiliza os serviços gratuitos da Open-Meteo para consultar informações meteorológicas.

- **Geocoding API:** https://geocoding-api.open-meteo.com/v1/search
- **Weather Forecast API:** https://api.open-meteo.com/v1/forecast
- **Site oficial:** https://open-meteo.com/

É necessária uma conexão ativa com a internet para realizar as consultas.

## Tratamento de erros

A API realiza validações e pode retornar os seguintes erros:

- **400 Bad Request:** JSON inválido, cidade ausente ou campo cidade vazio.
- **404 Not Found:** cidade não encontrada.
- **502 Bad Gateway:** falha na comunicação ou resposta inválida da API externa.
- **504 Gateway Timeout:** tempo limite excedido durante a consulta.

As respostas de erro são retornadas em formato JSON.
