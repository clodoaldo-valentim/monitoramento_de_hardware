import sys
import psutil
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtGui import QPixmap, QImage
from PySide6.QtCore import QTimer
from analise_hardware import Analisador

class HardwareInsight(QWidget):
    def __init__(self):
        super().__init__()
        self.analisador = Analisador()
        self.setWindowTitle("Hardware Insight - Data Science Desktop")
        self.resize(600, 500)

        self.layout = QVBoxLayout()

        self.label_status = QLabel("Monitorando Hardware...")
        self.label_grafico = QLabel("Aguardando dados...")
        self.label_grafico.setScaledContents(True)
        
        self.btn_exportar = QPushButton("Salvar Relatório (CSV)")
        self.btn_exportar.clicked.connect(self.exportar_csv)

        self.layout.addWidget(self.label_status)
        self.layout.addWidget(self.label_grafico)
        self.layout.addWidget(self.btn_exportar)
        self.setLayout(self.layout)

        # Timer para atualizar a cada 1 segundo
        self.timer = QTimer()
        self.timer.timeout.connect(self.atualizar_sistema)
        self.timer.start(1000)

    def atualizar_sistema(self):
        # Coleta dados com psutil
        cpu = psutil.cpu_percent()
        ram = psutil.virtual_memory().percent
        
        # Envia para o Pandas processar
        self.analisador.adicionar_leitura(cpu, ram)
        
        # Atualiza o gráfico na tela
        img_data = self.analisador.gerar_grafico()
        if img_data:
            img = QImage.fromData(img_data)
            self.label_grafico.setPixmap(QPixmap.fromImage(img))
        
        self.label_status.setText(f"CPU: {cpu}% | RAM: {ram}% | Registros: {len(self.analisador.dados)}")

    def exportar_csv(self):
        # O Pandas facilita muito a exportação!
        self.analisador.dados.to_csv("relatorio_hardware.csv", index=False)
        print("Dados exportados para relatorio_hardware.csv")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = HardwareInsight()
    win.show()
    sys.exit(app.exec())