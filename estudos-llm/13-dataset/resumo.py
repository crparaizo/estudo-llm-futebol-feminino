"""Resumo executável — Tema 13: dataset de avaliação (formato JSONL).

Antes de medir a qualidade de um modelo/RAG (temas 14 e 15), precisamos de um
DATASET DE AVALIAÇÃO: um conjunto curado de exemplos, cada um com a pergunta, a
resposta esperada (referência) e o contexto que embasa a resposta.

    corpus  ->  curadoria manual  ->  JSONL (um exemplo por linha)  ->  validação pydantic

Por que JSONL (um objeto JSON por linha)?
- Cada linha é independente: dá para ler em streaming, anexar e versionar no git
  (o diff mostra exemplo a exemplo).
- É o formato padrão de datasets de avaliação/fine-tuning no ecossistema de LLMs.

Este tema NÃO chama o LLM: só gera, salva e valida o dataset. O JSONL produzido é
conteúdo VERSIONADO (não é artefato de build) e serve de entrada para os temas 14 e 15.

Execução: `py -3.12 resumo.py` (não precisa de Ollama).
"""

from __future__ import annotations

import json
from pathlib import Path

from pydantic import BaseModel, Field, ValidationError

# Diretório onde o dataset versionado fica (data/avaliacao.jsonl).
DIR_DADOS = Path(__file__).resolve().parent / "data"
ARQUIVO_JSONL = DIR_DADOS / "avaliacao.jsonl"


class ExemploDeAvaliacao(BaseModel):
    """Um exemplo curado do dataset de avaliação.

    Campos:
    - pergunta: o que será perguntado ao modelo/RAG;
    - resposta_esperada: a referência (gabarito) usada pelas métricas;
    - contexto: o trecho do corpus que embasa a resposta (rastreabilidade);
    - palavras_chave: termos que uma boa resposta deve conter (métrica de cobertura);
    - fonte: citação da origem factual no corpus.
    """

    pergunta: str = Field(min_length=1)
    resposta_esperada: str = Field(min_length=1)
    contexto: str = Field(min_length=1)
    palavras_chave: list[str] = Field(default_factory=list)
    fonte: str = Field(min_length=1)


# Dataset curado manualmente a partir de shared/corpus/futebol_feminino.md.
# Fatos conferidos no corpus (fontes públicas reformuladas por licenciamento).
EXEMPLOS: list[ExemploDeAvaliacao] = [
    ExemploDeAvaliacao(
        pergunta="Quem é a maior artilheira da história das Copas do Mundo?",
        resposta_esperada="Marta, do Brasil, com 17 gols.",
        contexto=(
            "Marta é a maior artilheira da história das Copas do Mundo com 17 gols, "
            "recorde entre homens e mulheres."
        ),
        palavras_chave=["Marta", "17"],
        fonte="Marta (footballer) — Wikipedia",
    ),
    ExemploDeAvaliacao(
        pergunta="Quantos títulos de Copa do Mundo os Estados Unidos têm no feminino?",
        resposta_esperada="Quatro títulos (1991, 1999, 2015 e 2019).",
        contexto=(
            "Os Estados Unidos são a seleção mais vitoriosa da Copa do Mundo feminina, "
            "com 4 títulos: 1991, 1999, 2015 e 2019."
        ),
        palavras_chave=["quatro", "Estados Unidos"],
        fonte="FIFA Women's World Cup — Wikipedia",
    ),
    ExemploDeAvaliacao(
        pergunta="Qual seleção venceu a Copa do Mundo Feminina de 2023?",
        resposta_esperada="A Espanha, que venceu a Inglaterra por 1 a 0 na final.",
        contexto=(
            "A Espanha foi campeã da Copa do Mundo de 2023 ao vencer a Inglaterra por "
            "1–0 na final, o seu primeiro título mundial."
        ),
        palavras_chave=["Espanha", "2023"],
        fonte="FIFA Women's World Cup — Wikipedia",
    ),
    ExemploDeAvaliacao(
        pergunta="Quantos títulos da Copa América Feminina o Brasil conquistou?",
        resposta_esperada="Nove títulos, recorde do torneio.",
        contexto=(
            "O Brasil tem nove títulos da Copa América Feminina em dez edições, "
            "recorde do torneio, incluindo o de 2025."
        ),
        palavras_chave=["nove", "Copa América"],
        fonte="2025 Copa América Femenina — Wikipedia",
    ),
    ExemploDeAvaliacao(
        pergunta="Qual seleção foi campeã mundial feminina em 2011?",
        resposta_esperada="O Japão, primeira seleção asiática a vencer um Mundial sênior da FIFA.",
        contexto=(
            "O Japão foi campeão mundial em 2011, primeira seleção asiática a vencer um "
            "Mundial sênior da FIFA, batendo os EUA nos pênaltis."
        ),
        palavras_chave=["Japão", "2011"],
        fonte="2011 FIFA Women's World Cup — Wikipedia",
    ),
    ExemploDeAvaliacao(
        pergunta="Em que cidade o Brasil sediará a Copa do Mundo Feminina de 2027?",
        resposta_esperada="Não sei; o corpus informa apenas que o Brasil sediará a edição de 2027.",
        contexto=(
            "O Brasil sediará a Copa do Mundo Feminina de 2027, a primeira na América do "
            "Sul, mas o corpus não detalha a cidade-sede."
        ),
        palavras_chave=["não sei", "2027"],
        fonte="FIFA Women's World Cup — Wikipedia",
    ),
]


def gerar_jsonl(exemplos: list[ExemploDeAvaliacao], destino: Path) -> None:
    """Serializa os exemplos para JSONL (um objeto JSON por linha, UTF-8)."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    linhas = [ex.model_dump_json() for ex in exemplos]
    destino.write_text("\n".join(linhas) + "\n", encoding="utf-8")


def carregar_jsonl(origem: Path) -> list[ExemploDeAvaliacao]:
    """Lê o JSONL linha a linha, validando cada exemplo com pydantic."""
    exemplos: list[ExemploDeAvaliacao] = []
    with origem.open(encoding="utf-8") as arquivo:
        for numero, linha in enumerate(arquivo, start=1):
            linha = linha.strip()
            if not linha:
                continue
            try:
                exemplos.append(ExemploDeAvaliacao.model_validate_json(linha))
            except ValidationError as erro:
                raise ValueError(f"Linha {numero} inválida: {erro}") from erro
    return exemplos


def main() -> None:
    gerar_jsonl(EXEMPLOS, ARQUIVO_JSONL)
    print(f"Dataset salvo em: {ARQUIVO_JSONL}")

    carregados = carregar_jsonl(ARQUIVO_JSONL)
    print(f"Exemplos validados: {len(carregados)}\n")
    for i, exemplo in enumerate(carregados, start=1):
        print(f"[{i}] {exemplo.pergunta}")
        print(f"    esperada: {exemplo.resposta_esperada}")
        print(f"    palavras-chave: {', '.join(exemplo.palavras_chave)}")


if __name__ == "__main__":
    main()
