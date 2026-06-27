import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, 
                             QPushButton, QVBoxLayout, QFormLayout, QLineEdit, 
                             QTextEdit, QHBoxLayout, QMessageBox)
from PyQt5.QtCore import Qt

def Tambah():
    hasil.setText(str(int(angka1.text()) + int(angka2.text())))

def Kurang():
    hasil.setText(str(int(angka1.text()) - int(angka2.text())))
    
def Kali():
    hasil.setText(str(int(angka1.text()) * int(angka2.text())))

def Bagi():
    hasil.setText(str(int(angka1.text()) / int(angka2.text())))

def Hapus():
    angka1.clear()
    angka2.clear()
    hasil.setText("0")

app = QApplication(sys.argv)
window = QWidget()


layout = QVBoxLayout()
layoutForm = QFormLayout()
layoutH = QHBoxLayout()
layoutH2 = QHBoxLayout()

kalkulator = QLabel("Kalkulator")
kalkulator.setAlignment(Qt.AlignCenter)

angka1 = QLineEdit()
angka2 = QLineEdit()

tambah = QPushButton("+")
kurang = QPushButton("-")
kali = QPushButton("×")
bagi = QPushButton("÷")

hapus = QPushButton("Hapus")

hasil1 = QLabel("Hasil  :")
hasil = QLabel("0")



layout.addWidget(kalkulator)
layoutH2.addWidget(hasil1)
layoutH2.addWidget(hasil)
layout.addLayout(layoutH2)
layoutForm.addRow("Angka 1  :", angka1)
layoutForm.addRow("Angka 2  :", angka2)
layout.addLayout(layoutForm)
layoutH.addWidget(tambah)
layoutH.addWidget(kurang)
layoutH.addWidget(kali)
layoutH.addWidget(bagi)
layout.addLayout(layoutH)
layout.addWidget(hapus)




window.setLayout(layout)
window.show()

tambah.clicked.connect(Tambah)
kurang.clicked.connect(Kurang)
kali.clicked.connect(Kali)
bagi.clicked.connect(Bagi)
hapus.clicked.connect(Hapus)


sys.exit(app.exec_())