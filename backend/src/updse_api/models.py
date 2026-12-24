from datetime import datetime, timezone
from enum import StrEnum
from pydantic import BaseModel, Field, HttpUrl


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


class PrincipleStatus(StrEnum):
    proposed = "proposed"
    under_review = "under_review"
    candidate = "candidate"
    supported = "supported"
    replicated = "replicated"
    bounded = "bounded"
    rejected = "rejected"
    superseded = "superseded"


class ResearchProjectCreate(BaseModel):
    title: str = Field(min_length=3, max_length=160)
    domain: str = Field(min_length=2, max_length=120)
    objective: str = Field(min_length=10, max_length=5000)
    success_metrics: list[str] = Field(default_factory=list)
    constraints: list[str] = Field(default_factory=list)


class SourceCreate(BaseModel):
    title: str = Field(min_length=2, max_length=500)
    source_type: str = Field(min_length=2, max_length=80)
    url: HttpUrl | None = None
    creator_or_publisher: str | None = None
    published_at: str | None = None
    license_or_access_basis: str = Field(min_length=3, max_length=1000)
    rights_status: str = "unknown"
    notes: str | None = None


class ObservationCreate(BaseModel):
    source_id: str | None = None
    claim: str = Field(min_length=5, max_length=5000)
    location: str | None = None
    extraction_method: str = Field(min_length=2, max_length=500)
    confidence: float = Field(ge=0, le=1)


class PrincipleCreate(BaseModel):
    title: str = Field(min_length=3, max_length=180)
    statement: str = Field(min_length=10, max_length=5000)
    mechanism: str = Field(min_length=10)
    scope: str = Field(min_length=3)
    assumptions: list[str] = Field(default_factory=list)
    boundary_conditions: list[str] = Field(default_factory=list)
    counterexamples: list[str] = Field(default_factory=list)
    evidence_ids: list[str] = Field(default_factory=list)
    falsification_plan: str = Field(min_length=10)
    confidence: float = Field(ge=0, le=1)
    status: PrincipleStatus = PrincipleStatus.proposed


class EvidenceCreate(BaseModel):
    observation_id: str
    relationship: str = Field(pattern="^(supports|contradicts|contextualizes)$")
    rationale: str = Field(min_length=5, max_length=3000)


class LocalFileMetadataCreate(BaseModel):
    file_name: str = Field(min_length=1, max_length=500)
    media_type: str = Field(min_length=2, max_length=160)
    byte_size: int = Field(ge=0, le=2_000_000_000)
    sha256: str = Field(pattern="^[a-fA-F0-9]{64}$")
    license_or_access_basis: str = Field(min_length=3, max_length=1000)
    rights_status: str = "to_be_verified"
