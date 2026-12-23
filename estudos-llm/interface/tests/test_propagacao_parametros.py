"""Testes de PROPAGAÇÃO dos parâmetros da UI até o cliente Ollama.

Provam que, dado um ``ParametrosLLM`` (ou ``overrides``) com modelo/temperature/
top_p específicos, a execução dos temas repassa esses valores ao cliente. Nunca
chamam o Ollama real: o cliente é substituído por um fake via ``monkeypatch`` e os
módulos ``resumo.py`` são carregados com ``carregar_modulo_resumo``.

Cobre quatro estratégias:
  - IMPORT com ``ChatOllama`` do langchain (tema 02, chamando o builder direto);
  - IMPORT com o cliente CRU ``ollama.chat`` (tema 01);
  - IMPORT via ADAPTADOR do registro (``obter('02').executor(...)``, caminho
    end-to-end UI -> adaptador -> resumo.py -> cliente);
  - HTTP a nível de FUNÇÃO (tema 12, chamando ``perguntar`` sem subir uvicorn).
"""

from __future__ import annotations

import langchain_ollama
from langchain_core.messages import AIMessage
from langchain_core.runnables import Runnable

from interface_estudos.dominio.parametros import ParametrosLLM
from interface_estudos.execucao.executor_import import carregar_modulo_resumo
from interface_estudos.registro.registro_temas import obter
from interface_estudos.registro.temas._base import caminhos


class FakeChatOllama(Runnable):
    """Dublê de ``ChatOllama`` que guarda os kwargs do construtor.

    É um ``Runnable`` do langchain para encaixar no pipeline LCEL
    (``prompt | llm | parser``) sem tocar no Ollama real: ``invoke`` devolve um
    objeto com ``.content`` fixo (texto que o ``StrOutputParser`` repassa).
    """

    ultima_instancia: "FakeChatOllama | None" = None

    def __init__(self, **kwargs):
        self.kwargs = kwargs
        FakeChatOllama.ultima_instancia = self

    def invoke(self, _entrada, config=None, **kwargs):
        # AIMessage para o StrOutputParser extrair o texto e, no tema 12, para a
        # função perguntar() ler `.content`.
        return AIMessage(content="resposta fixa")


class FakeOllamaChat:
    """Dublê de ``ollama.chat`` que captura model e options recebidos."""

    def __init__(self):
        self.model = None
        self.options = None

    def __call__(self, *, model, messages, options):
        self.model = model
        self.options = options
        return {"message": {"content": "resposta fixa"}}


# --------------------------------------------------------------------------- #
# Estratégia IMPORT — langchain ChatOllama (tema 02, builder direto).
# --------------------------------------------------------------------------- #
def test_import_chatollama_recebe_overrides(monkeypatch):
    _, resumo_py = caminhos("02-langchain")
    modulo = carregar_modulo_resumo(resumo_py)
    monkeypatch.setattr(modulo, "ChatOllama", FakeChatOllama)

    modulo.construir_chain(
        overrides={"modelo": "llama3.2:3b", "temperature": 0.9, "top_p": 0.1}
    )

    kwargs = FakeChatOllama.ultima_instancia.kwargs
    assert kwargs["model"] == "llama3.2:3b"
    assert kwargs["temperature"] == 0.9
    assert kwargs["top_p"] == 0.1


# --------------------------------------------------------------------------- #
# Estratégia IMPORT — cliente CRU ollama.chat (tema 01).
# --------------------------------------------------------------------------- #
def test_import_cliente_cru_recebe_overrides(monkeypatch):
    _, resumo_py = caminhos("01-llm-ollama")
    modulo = carregar_modulo_resumo(resumo_py)
    fake = FakeOllamaChat()
    monkeypatch.setattr(modulo.ollama, "chat", fake)

    modulo.executar(
        overrides={
            "modelo": "llama3.2:3b",
            "temperature": 0.9,
            "top_p": 0.1,
            "num_ctx": 4096,
            "num_predict": 128,
        }
    )

    assert fake.model == "llama3.2:3b"
    assert fake.options["temperature"] == 0.9
    assert fake.options["top_p"] == 0.1
    assert fake.options["num_ctx"] == 4096
    assert fake.options["num_predict"] == 128


# --------------------------------------------------------------------------- #
# Estratégia IMPORT via ADAPTADOR do registro (end-to-end).
# --------------------------------------------------------------------------- #
def test_adaptador_registro_propaga_ate_o_cliente(monkeypatch):
    # O executor_parametrizado recarrega o resumo.py dentro do callable, então o
    # ChatOllama precisa ser trocado no PACOTE langchain_ollama (de onde o módulo
    # faz `from langchain_ollama import ChatOllama` ao ser recarregado).
    FakeChatOllama.ultima_instancia = None
    monkeypatch.setattr(langchain_ollama, "ChatOllama", FakeChatOllama)

    tema = obter("02")
    resultado = tema.executor(ParametrosLLM(modelo="llama3.2:3b", temperature=0.9))

    assert resultado.ok is True, resultado.erro
    kwargs = FakeChatOllama.ultima_instancia.kwargs
    assert kwargs["model"] == "llama3.2:3b"
    assert kwargs["temperature"] == 0.9


# --------------------------------------------------------------------------- #
# Estratégia HTTP a nível de FUNÇÃO (tema 12).
# --------------------------------------------------------------------------- #
def test_http_funcao_perguntar_recebe_corpo(monkeypatch):
    # Teste de nível de função: chama perguntar(PerguntaIn(...)) direto, sem subir
    # uvicorn. O caminho uvicorn/HTTP real NÃO é exercido aqui (sem Ollama).
    _, resumo_py = caminhos("12-bfa")
    modulo = carregar_modulo_resumo(resumo_py)
    monkeypatch.setattr(modulo, "ChatOllama", FakeChatOllama)
    FakeChatOllama.ultima_instancia = None

    entrada = modulo.PerguntaIn(
        pergunta="Quantos títulos a Alemanha tem?",
        modelo="llama3.2:3b",
        temperature=0.7,
    )
    resposta = modulo.perguntar(entrada)

    assert resposta.resposta == "resposta fixa"
    kwargs = FakeChatOllama.ultima_instancia.kwargs
    assert kwargs["model"] == "llama3.2:3b"
    assert kwargs["temperature"] == 0.7


# --------------------------------------------------------------------------- #
# Estratégia SUBPROCESSO (tema 07): não usa Ollama, não propaga parâmetros.
# --------------------------------------------------------------------------- #
def test_subprocesso_tema_07_nao_usa_ollama():
    tema = obter("07")
    assert tema.usa_ollama is False
    assert tema.parametros_configuraveis == []
