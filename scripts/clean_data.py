import pandas as pd
import numpy as np
import sqlite3
import os
from datetime import datetime, timedelta

def generate_and_clean_data():
    print("🚀 Iniciando Pipeline de Dados E-commerce...")

    # 1. GERANDO VOLUME DE DADOS (Simulação de 1000 vendas)
    np.random.seed(42)
    n_rows = 1000
    
    produtos = ['Smartphone', 'Laptop', 'Fone de Ouvido', 'Monitor', 'Teclado', 'Mouse']
    categorias = ['Eletrônicos', 'Informática', 'Acessórios', 'Informática', 'Acessórios', 'Acessórios']
    
    data = {
        'order_id': range(1000, 1000 + n_rows),
        'data_venda': [(datetime(2025, 1, 1) + timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(n_rows)],
        'produto': np.random.choice(produtos, n_rows),
        'quantidade': np.random.randint(1, 5, n_rows),
        'preco_unitario': np.random.uniform(50.0, 5000.0, n_rows).round(2),
        'cliente_id': np.random.randint(500, 900, n_rows)
    }
    
    df = pd.DataFrame(data)
    
    # 2. LIMPEZA E FORMATAÇÃO
    # Adicionando coluna de Total (Engenharia de Atributos)
    df['faturamento_total'] = df['quantidade'] * df['preco_unitario']
    
    # Garantindo que a data seja reconhecida como data
    df['data_venda'] = pd.to_datetime(df['data_venda'])
    
    # Criando as pastas se não existirem
    os.makedirs('data/processed', exist_ok=True)
    
    # 3. SALVANDO EM SQLITE (O Coração do Projeto)
    conn = sqlite3.connect('data/ecommerce.db')
    df.to_sql('vendas', conn, if_exists='replace', index=False)
    conn.close()
    
    # Salvando uma cópia em CSV para o Dashboard
    df.to_csv('data/processed/cleaned_data.csv', index=False)
    
    print(f"✅ Sucesso! {n_rows} linhas processadas.")
    print("✅ Banco de Dados 'ecommerce.db' criado em /data.")
    print("✅ CSV para Dashboard criado em /data/processed.")

if __name__ == "__main__":
    generate_and_clean_data()
