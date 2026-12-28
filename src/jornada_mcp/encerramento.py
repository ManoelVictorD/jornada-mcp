"""Encerramento gracioso do servidor MCP (ESP-10, 2026-12-28).

SIGTERM e SIGINT não matam o processo no meio da saída: o manipulador
levanta EncerramentoGracioso, o laço do transporte desmonta a conexão
e o processo termina com código zero. As ferramentas são de leitura
sobre snapshot em memória, sem escrita para drenar; se alguma passar
a gravar estado, a descarga entra aqui antes de sair.
"""

from __future__ import annotations

import signal
from collections.abc import Callable
from types import FrameType
from typing import TypeVar

T = TypeVar("T")

SINAIS_DE_TERMINO = (signal.SIGTERM, signal.SIGINT)


class EncerramentoGracioso(Exception):
    """Sinal de término recebido; encerrar limpo, sem erro."""

    def __init__(self, sinal: int) -> None:
        super().__init__(f"sinal {sinal} recebido, encerrando o jornada-mcp")
        self.sinal = sinal


def _manipulador(sinal: int, _quadro: FrameType | None) -> None:
    raise EncerramentoGracioso(sinal)


def executar_com_encerramento_gracioso(funcao: Callable[[], T]) -> T | None:
    """Roda a função com SIGTERM e SIGINT convertidos em saída limpa.

    Devolve o resultado da função, ou None quando o término veio de
    sinal. Os manipuladores anteriores são restaurados ao sair, para
    não vazar comportamento para quem importar o módulo.
    """
    anteriores = {sinal: signal.getsignal(sinal) for sinal in SINAIS_DE_TERMINO}
    for sinal in SINAIS_DE_TERMINO:
        signal.signal(sinal, _manipulador)
    try:
        return funcao()
    except EncerramentoGracioso:
        return None
    finally:
        for sinal, anterior in anteriores.items():
            signal.signal(sinal, anterior)
