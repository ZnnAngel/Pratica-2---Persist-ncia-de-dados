import requests
import sqlite3
from datetime import datetime

# 🔑 Sua chave pessoal da HG Brasil
API_KEY = 'a7e6246e'
API_URL = f'https://api.hgbrasil.com/finance?format=json-cors&key={API_KEY}'

# 🌐 Requisição à API
try:
    response = requests.get(API_URL)
    response.raise_for_status()
    data = response.json()
except Exception as e:
    print(f'Erro ao acessar a API: {e}')
    exit()

# 💰 Extração das cotações
try:
    dolar = data['results']['currencies']['USD']['buy']
    euro = data['results']['currencies']['EUR']['buy']
    data_atual = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
except KeyError:
    print('Erro ao extrair dados da resposta da API.')
    exit()

# 🗃️ Conexão com o banco SQLite
try:
    conn = sqlite3.connect('bdcotacoes.db')
    cursor = conn.cursor()

    # 💾 Inserção dos dados na tabela já existente
    cursor.execute('INSERT INTO moedas (Data, Dolar, Euro) VALUES (?, ?, ?)', (data_atual, dolar, euro))
    conn.commit()
    conn.close()

    print(f'Dados salvos com sucesso:\nData: {data_atual}\nDólar: R${dolar:.2f}\nEuro: R${euro:.2f}')
except Exception as e:
    print(f'Erro ao salvar no banco de dados: {e}')
