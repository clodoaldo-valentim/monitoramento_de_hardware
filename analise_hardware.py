import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO

class Analisador:
    def __init__(self):
        # Criamos um DataFrame vazio para armazenar o histórico
        self.dados = pd.DataFrame(columns=['CPU', 'RAM'])

    def adicionar_leitura(self, cpu, ram):
        # Adiciona uma nova linha de dados
        nova_linha = pd.DataFrame({'CPU': [cpu], 'RAM': [ram]})
        self.dados = pd.concat([self.dados, nova_linha], ignore_index=True)
        
        # Mantém apenas as últimas 60 leituras (1 minuto)
        if len(self.dados) > 60:
            self.dados = self.dados.tail(60)

    def gerar_grafico(self):
        if self.dados.empty:
            return None
        
        # Criando o gráfico com Matplotlib
        plt.figure(figsize=(5, 3), dpi=100)
        plt.plot(self.dados['CPU'], label='CPU %', color='red')
        plt.plot(self.dados['RAM'], label='RAM %', color='blue')
        plt.ylim(0, 100)
        plt.legend()
        plt.title("Desempenho em Tempo Real")
        plt.grid(True, linestyle='--', alpha=0.6)
        
        # Salva o gráfico em memória (buffer) para o PySide6 ler
        buffer = BytesIO()
        plt.savefig(buffer, format='png')
        plt.close()
        return buffer.getvalue()