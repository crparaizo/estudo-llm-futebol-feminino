"""Métricas determinísticas (puras: string -> float), sem LLM.

Cada métrica satisfaz a port `Metrica`. A normalização (minúsculas, sem acento)
é compartilhada para que a comparação não dependa de maiúsculas/acentuação.
"""

from __future__ import annotations

import unicodedata

from futebol_avaliacao.domain.entidades import ExemploAvaliado


def normalizar(texto: str) -> str:
    """Minúsculas, sem acentos e com espaços colapsados."""
    sem_acento = "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )
    return " ".join(sem_acento.lower().split())


class ExactMatch:
    """1.0 se a resposta é idêntica ao gabarito (normalizados); senão 0.0."""

    nome = "exact_match"

    def pontuar(self, exemplo: ExemploAvaliado) -> float:
        return float(
            normalizar(exemplo.resposta_modelo) == normalizar(exemplo.resposta_esperada)
        )


class SubstringMatch:
    """1.0 se o gabarito aparece como trecho dentro da resposta; senão 0.0."""

    nome = "substring_match"

    def pontuar(self, exemplo: ExemploAvaliado) -> float:
        return float(
            normalizar(exemplo.resposta_esperada) in normalizar(exemplo.resposta_modelo)
        )


class CoberturaDeChaves:
    """Fração das palavras-chave presentes na resposta (0.0 a 1.0)."""

    nome = "cobertura_chaves"

    def pontuar(self, exemplo: ExemploAvaliado) -> float:
        if not exemplo.palavras_chave:
            return 1.0
        resposta = normalizar(exemplo.resposta_modelo)
        presentes = sum(
            1 for chave in exemplo.palavras_chave if normalizar(chave) in resposta
        )
        return presentes / len(exemplo.palavras_chave)
