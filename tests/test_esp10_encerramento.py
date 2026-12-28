"""ESP-10 (2026-12-28): SIGTERM e SIGINT encerram o servidor limpo."""

from __future__ import annotations

import os
import signal

from jornada_mcp.encerramento import (
    SINAIS_DE_TERMINO,
    EncerramentoGracioso,
    executar_com_encerramento_gracioso,
)


def test_resultado_normal_atravessa_sem_alteracao():
    assert executar_com_encerramento_gracioso(lambda: 42) == 42


def test_sigterm_vira_saida_limpa_e_restaura_manipulador():
    anterior = signal.getsignal(signal.SIGTERM)

    def esperar_sinal():
        os.kill(os.getpid(), signal.SIGTERM)
        raise AssertionError("o sinal tinha que interromper a espera")

    assert executar_com_encerramento_gracioso(esperar_sinal) is None
    assert signal.getsignal(signal.SIGTERM) == anterior


def test_sigint_tambem_encerra_limpo():
    def esperar_sinal():
        os.kill(os.getpid(), signal.SIGINT)
        raise AssertionError("o sinal tinha que interromper a espera")

    assert executar_com_encerramento_gracioso(esperar_sinal) is None


def test_excecao_carrega_o_sinal_recebido():
    erro = EncerramentoGracioso(signal.SIGTERM)
    assert erro.sinal == signal.SIGTERM
    assert set(SINAIS_DE_TERMINO) == {signal.SIGTERM, signal.SIGINT}
