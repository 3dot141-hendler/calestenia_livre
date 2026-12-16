"""Schemas Pydantic v2 para registro de sessões e resumo semanal."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

SessionTag = Literal["A", "B", "Aquec.", "Along."]


class SessionCreate(BaseModel):
    """Payload para registrar uma sessão de treino concluída."""

    model_config = ConfigDict(populate_by_name=True)

    client_uuid: str | None = Field(default=None, alias="clientUuid")
    mode: str = Field(min_length=1, max_length=32)
    session_tag: SessionTag = Field(alias="sessionTag")
    duration_seconds: int = Field(alias="durationSeconds", ge=1)
    completed_exercises: int = Field(alias="completedExercises", ge=0)


class SessionOut(BaseModel):
    """Registro persistido de uma sessão de treino."""

    model_config = ConfigDict(populate_by_name=True)

    id: int
    client_uuid: str | None = Field(default=None, alias="clientUuid")
    mode: str
    session_tag: str = Field(alias="sessionTag")
    duration_seconds: int = Field(alias="durationSeconds")
    completed_exercises: int = Field(alias="completedExercises")
    created_at: str = Field(alias="createdAt")


class TrackerSummaryOut(BaseModel):
    """Resumo semanal compatível com o rastreador A/B do MVP."""

    model_config = ConfigDict(populate_by_name=True)

    total: int
    last: str | None
    next_suggested: Literal["A", "B"] = Field(alias="nextSuggested")
