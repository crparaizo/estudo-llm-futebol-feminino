"""Adapters Ollama do juiz e do modelo avaliado (parametrizados por modelo).

Único módulo que importa langchain-ollama. O `OllamaJuiz` usa `with_structured_output`
(padrão do tema 03) para devolver um `Veredito` validado. O modelo do juiz é passado
na config e DEVE ser distinto (e maior) que o do avaliado.
"""

from __future__ import annotations

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from futebol_juiz.domain.modelos import CasoDeJulgamento, Veredito
from futebol_juiz.infrastructure.config import ParametrosModelo

RUBRICA = (
    "Você é um avaliador rigoroso de respostas sobre futebol feminino. Dê uma NOTA de 0 a "
    "10 comparando a RESPOSTA do modelo com a RESPOSTA ESPERADA (gabarito):\n"
    "- 10: factualmente igual ao gabarito (paráfrase aceita);\n"
    "- 5: parcialmente correta ou incompleta;\n"
    "- 0: incorreta, inventada ou fora do tema.\n"
    "Ignore diferenças de estilo; avalie só o conteúdo factual. Justifique em uma frase."
)


class OllamaJuiz:
    """Implementa `Juiz` com um modelo MAIOR e saída estruturada `Veredito`."""

    def __init__(self, params: ParametrosModelo):
        self._params = params
        llm = ChatOllama(
            model=params.modelo,
            temperature=params.temperature,
            num_ctx=params.num_ctx,
            seed=params.seed,
        )
        self._runnable = llm.with_structured_output(Veredito)

    def julgar(self, caso: CasoDeJulgamento) -> Veredito:
        return self._runnable.invoke(
            f"{RUBRICA}\n\n"
            f"PERGUNTA: {caso.pergunta}\n"
            f"RESPOSTA ESPERADA: {caso.resposta_esperada}\n"
            f"RESPOSTA DO MODELO: {caso.resposta_modelo}"
        )


class OllamaModeloAvaliado:
    """Implementa `ModeloAvaliado` com o modelo MENOR (qwen3:0.6b)."""

    def __init__(self, params: ParametrosModelo):
        self._params = params
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", "Responda em português do Brasil, de forma curta e factual."),
                ("human", "{pergunta}"),
            ]
        )
        llm = ChatOllama(
            model=params.modelo,
            temperature=params.temperature,
            num_ctx=params.num_ctx,
            num_predict=params.num_predict,
            seed=params.seed,
        )
        self._chain = prompt | llm | StrOutputParser()

    def responder(self, pergunta: str) -> str:
        return self._chain.invoke({"pergunta": pergunta})
