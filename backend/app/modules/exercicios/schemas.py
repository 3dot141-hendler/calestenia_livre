"""Schemas Pydantic v2 para o domínio de exercícios."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

BlockKey = Literal["warmup", "circuitA", "circuitB", "cooldown"]
ExerciseType = Literal["time", "reps"]


class ExerciseSplit(BaseModel):
    """Evento intermediário de áudio em exercícios cronometrados."""

    model_config = ConfigDict(populate_by_name=True)

    at_remaining: int = Field(alias="atRemaining", ge=1)
    text: str


class ExerciseOut(BaseModel):
    """Representação completa de um exercício no catálogo e na execução."""

    model_config = ConfigDict(populate_by_name=True)

    id: str
    block_key: BlockKey = Field(alias="blockKey")
    block_name: str = Field(alias="blockName")
    sort_order: int = Field(alias="sortOrder")
    name: str
    type: ExerciseType
    duration: int | None = None
    duration_key: str | None = Field(default=None, alias="durationKey")
    reps: int | None = None
    unilateral: bool = False
    side_label: list[str] | None = Field(default=None, alias="sideLabel")
    target_label: str = Field(alias="targetLabel")
    execution: str
    breathing: str
    errors: str
    prep_speech: str = Field(alias="prepSpeech")
    mid_cue: str | None = Field(default=None, alias="midCue")
    splits: list[ExerciseSplit] | None = None
    svg_path: str = Field(alias="svgPath")


class ExerciseCatalogOut(BaseModel):
    """Catálogo agrupado por bloco, compatível com o contrato do frontend."""

    warmup: list[ExerciseOut]
    circuitA: list[ExerciseOut]
    circuitB: list[ExerciseOut]
    cooldown: list[ExerciseOut]
