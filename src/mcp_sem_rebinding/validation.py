"""Modelos fechados dos argumentos das ferramentas."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator

from .sanitize import validar_texto

CHAVES_PUBLICAS = ("caso_cve", "limites_transporte", "checklist_porta", "hosts_aceitos")


class EcoValidado(BaseModel):
    model_config = ConfigDict(extra="forbid")

    texto: str = Field(default="", max_length=500)

    @field_validator("texto")
    @classmethod
    def _texto_seguro(cls, valor: str) -> str:
        return validar_texto(valor)


class SimulacaoRequisicao(BaseModel):
    """Hipótese de requisição para a ferramenta de conferência.

    Não recebe token de verdade: recebe apenas se um token valido
    acompanharia a chamada. Segredo real não atravessa ferramenta.
    """

    model_config = ConfigDict(extra="forbid")

    metodo: str = Field(default="POST", max_length=16)
    host: str = Field(default="", max_length=255)
    origin: str = Field(default="", max_length=255)
    token_valido: bool = False
    corpo_bytes: int = Field(default=0, ge=0, le=10_000_000)

    @field_validator("metodo", "host", "origin")
    @classmethod
    def _sem_controle(cls, valor: str) -> str:
        return validar_texto(valor, maximo=255)
