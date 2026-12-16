
import ctypes
import os
import sys
from ctypes import wintypes

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices, QFont, QCursor, QIcon
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QFrame
)


def _obter_versao_executavel():
    if not getattr(sys, "frozen", False):
        return "Modo Debug"

    class VS_FIXEDFILEINFO(ctypes.Structure):
        _fields_ = [
            ("dwSignature", wintypes.DWORD),
            ("dwStrucVersion", wintypes.DWORD),
            ("dwFileVersionMS", wintypes.DWORD),
            ("dwFileVersionLS", wintypes.DWORD),
            ("dwProductVersionMS", wintypes.DWORD),
            ("dwProductVersionLS", wintypes.DWORD),
            ("dwFileFlagsMask", wintypes.DWORD),
            ("dwFileFlags", wintypes.DWORD),
            ("dwFileOS", wintypes.DWORD),
            ("dwFileType", wintypes.DWORD),
            ("dwFileSubtype", wintypes.DWORD),
            ("dwFileDateMS", wintypes.DWORD),
            ("dwFileDateLS", wintypes.DWORD),
        ]

    try:
        caminho_exe = sys.executable
        dll = ctypes.WinDLL("version", use_last_error=True)

        tamanho = dll.GetFileVersionInfoSizeW(caminho_exe, None)
        if not tamanho:
            return "Versão não disponível"

        buffer = ctypes.create_string_buffer(tamanho)

        if not dll.GetFileVersionInfoW(caminho_exe, 0, tamanho, buffer):
            return "Versão não disponível"

        ponteiro = ctypes.c_void_p()
        comprimento = wintypes.UINT()

        if not dll.VerQueryValueW(buffer, "\\", ctypes.byref(ponteiro), ctypes.byref(comprimento)):
            return "Versão não disponível"

        info = ctypes.cast(ponteiro, ctypes.POINTER(VS_FIXEDFILEINFO)).contents

        versao_ms = info.dwProductVersionMS
        versao_ls = info.dwProductVersionLS

        if not versao_ms and not versao_ls:
            versao_ms = info.dwFileVersionMS
            versao_ls = info.dwFileVersionLS

        return f"{versao_ms >> 16}.{versao_ms & 0xFFFF}.{versao_ls >> 16}.{versao_ls & 0xFFFF}"

    except Exception:
        return "Versão não disponível"


def abrir_sobre(parent, nome_app, titulo_app, caminho_icone=None):
    janela = QDialog(parent)
    janela.setWindowTitle("Sobre")
    janela.setFixedSize(440, 300)
    janela.setWindowModality(Qt.WindowModal)

    if caminho_icone and os.path.exists(caminho_icone):
        janela.setWindowIcon(QIcon(caminho_icone))

    janela.setStyleSheet("font-family: 'Segoe UI';")

    layout_principal = QVBoxLayout(janela)
    layout_principal.setContentsMargins(0, 0, 0, 0)
    layout_principal.setSpacing(0)

    # CABEÇALHO
    frame_cabecalho = QFrame()
    frame_cabecalho.setContentsMargins(20, 10, 20, 8)

    layout_cabecalho = QVBoxLayout(frame_cabecalho)
    layout_cabecalho.setContentsMargins(0, 0, 0, 0)
    layout_cabecalho.setSpacing(3)

    lbl_nome = QLabel(nome_app)
    lbl_nome.setAlignment(Qt.AlignCenter)
    lbl_nome.setFont(QFont("Segoe UI", 16, QFont.Bold))

    lbl_titulo = QLabel(titulo_app)
    lbl_titulo.setAlignment(Qt.AlignCenter)
    lbl_titulo.setFont(QFont("Segoe UI", 9))

    layout_cabecalho.addWidget(lbl_nome)
    layout_cabecalho.addWidget(lbl_titulo)

    layout_principal.addWidget(frame_cabecalho)

    # DIVISÓRIA DO CABEÇALHO
    divisoria_cabecalho = QFrame()
    divisoria_cabecalho.setFrameShape(QFrame.HLine)
    divisoria_cabecalho.setFrameShadow(QFrame.Sunken)

    layout_principal.addWidget(divisoria_cabecalho)

    # CORPO
    frame_corpo = QFrame()
    frame_corpo.setContentsMargins(24, 12, 24, 12)

    layout_corpo = QVBoxLayout(frame_corpo)
    layout_corpo.setContentsMargins(0, 0, 0, 0)
    layout_corpo.setSpacing(0)

    lbl_licenca = QLabel("Licença: MIT License")
    lbl_licenca.setContentsMargins(0, 0, 0, 7)

    lbl_versao = QLabel(f"Versão: {_obter_versao_executavel()}")
    lbl_versao.setContentsMargins(0, 0, 0, 12)

    lbl_contato = QLabel("Contato / Sugestões / Propostas:")

    lbl_email = QLabel('<a href="mailto:devbrax.software@gmail.com">devbrax.software@gmail.com</a>')
    lbl_email.setTextFormat(Qt.RichText)
    lbl_email.setTextInteractionFlags(Qt.TextBrowserInteraction)
    lbl_email.setOpenExternalLinks(True)
    lbl_email.setCursor(QCursor(Qt.PointingHandCursor))
    lbl_email.setStyleSheet("color: #0066cc; font-size: 9pt;")
    lbl_email.setContentsMargins(0, 3, 0, 0)

    layout_corpo.addWidget(lbl_licenca)
    layout_corpo.addWidget(lbl_versao)
    layout_corpo.addWidget(lbl_contato)
    layout_corpo.addWidget(lbl_email)
    layout_corpo.addStretch()

    layout_principal.addWidget(frame_corpo, 1)

    # DIVISÓRIA DO RODAPÉ
    divisoria_rodape = QFrame()
    divisoria_rodape.setFrameShape(QFrame.HLine)
    divisoria_rodape.setFrameShadow(QFrame.Sunken)

    layout_principal.addWidget(divisoria_rodape)

    # RODAPÉ
    frame_rodape = QFrame()
    frame_rodape.setContentsMargins(20, 8, 20, 8)

    layout_rodape = QHBoxLayout(frame_rodape)
    layout_rodape.setContentsMargins(0, 0, 0, 0)
    layout_rodape.setSpacing(0)

    lbl_copyright = QLabel("Devbrax Software ©")
    lbl_copyright.setFont(QFont("Segoe UI", 8))

    lbl_site = QLabel('<a href="https://devbrax-software.github.io/">devbrax-software.github.io</a>')
    lbl_site.setTextFormat(Qt.RichText)
    lbl_site.setTextInteractionFlags(Qt.TextBrowserInteraction)
    lbl_site.setOpenExternalLinks(True)
    lbl_site.setCursor(QCursor(Qt.PointingHandCursor))
    lbl_site.setStyleSheet("color: #0066cc; font-size: 9pt;")

    layout_rodape.addWidget(lbl_copyright)
    layout_rodape.addStretch()
    layout_rodape.addWidget(lbl_site)

    layout_principal.addWidget(frame_rodape)

    # CENTRALIZAR EM RELAÇÃO À JANELA PRINCIPAL
    if parent:
        posicao = parent.frameGeometry().center()
        janela.move(posicao.x() - janela.width() // 2, posicao.y() - janela.height() // 2)

    janela.exec()
