import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .models import EvidenceCreate, LocalFileMetadataCreate, ObservationCreate, PrincipleCreate, ResearchProjectCreate, SourceCreate
from .sample_data import STAGES

DB_PATH = Path(os.getenv("UPDSE_DB_PATH", "data/updse.db"))
app = FastAPI(title="UPDSE API", version="0.2.0", description="Research and principle-discovery platform API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("UPDSE_CORS_ORIGINS", "http://localhost:5173").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@contextmanager
def db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def initialize():
    with db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS projects (
          id TEXT PRIMARY KEY, title TEXT NOT NULL, domain TEXT NOT NULL, objective TEXT NOT NULL,
          success_metrics TEXT NOT NULL, constraints_json TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS sources (
          id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
          title TEXT NOT NULL, source_type TEXT NOT NULL, url TEXT, creator_or_publisher TEXT,
          published_at TEXT, license_or_access_basis TEXT NOT NULL, rights_status TEXT NOT NULL,
          notes TEXT, retrieved_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS observations (
          id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
          source_id TEXT REFERENCES sources(id) ON DELETE SET NULL, claim TEXT NOT NULL,
          location TEXT, extraction_method TEXT NOT NULL, confidence REAL NOT NULL, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS principles (
          id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
          title TEXT NOT NULL, statement TEXT NOT NULL, mechanism TEXT NOT NULL, scope TEXT NOT NULL,
          assumptions TEXT NOT NULL, boundary_conditions TEXT NOT NULL, counterexamples TEXT NOT NULL,
          evidence_ids TEXT NOT NULL, falsification_plan TEXT NOT NULL, confidence REAL NOT NULL,
          status TEXT NOT NULL, created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS evidence (
          id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
          principle_id TEXT NOT NULL REFERENCES principles(id) ON DELETE CASCADE,
          observation_id TEXT NOT NULL REFERENCES observations(id) ON DELETE CASCADE,
          relationship TEXT NOT NULL, rationale TEXT NOT NULL, created_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_sources_project ON sources(project_id);
        CREATE INDEX IF NOT EXISTS idx_observations_project ON observations(project_id);
        CREATE INDEX IF NOT EXISTS idx_principles_project ON principles(project_id);
        CREATE TABLE IF NOT EXISTS ingestion_jobs (
          id TEXT PRIMARY KEY, project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
          source_id TEXT NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
          adapter_id TEXT NOT NULL, file_name TEXT NOT NULL, media_type TEXT NOT NULL,
          byte_size INTEGER NOT NULL, sha256 TEXT NOT NULL, status TEXT NOT NULL,
          progress INTEGER NOT NULL, message TEXT NOT NULL, created_at TEXT NOT NULL,
          updated_at TEXT NOT NULL, UNIQUE(project_id, sha256)
        );
        CREATE INDEX IF NOT EXISTS idx_ingestion_jobs_project ON ingestion_jobs(project_id);
        """)


initialize()


def row_dict(row):
    return dict(row) if row else None


def require_project(project_id: str):
    with db() as conn:
        exists = conn.execute("SELECT 1 FROM projects WHERE id=?", (project_id,)).fetchone()
    if not exists:
        raise HTTPException(404, "Project not found")


def decode_project(row):
    item = row_dict(row)
    if item:
        item["success_metrics"] = json.loads(item["success_metrics"])
        item["constraints"] = json.loads(item.pop("constraints_json"))
    return item


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "updse-api", "version": app.version, "storage": "sqlite"}


@app.get("/api/dashboard")
def dashboard():
    with db() as conn:
        projects = [decode_project(r) for r in conn.execute("SELECT * FROM projects ORDER BY created_at DESC")]
        counts = {table: conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
                  for table in ("sources", "observations", "principles")}
    return {"projects": projects, "sources_count": counts["sources"],
            "observations_count": counts["observations"], "principles_count": counts["principles"],
            "experiments_count": 0, "stages": STAGES,
            "notice": "SQLite persistence is active. AI integrations are not enabled."}


@app.get("/api/projects")
def list_projects():
    with db() as conn:
        return [decode_project(r) for r in conn.execute("SELECT * FROM projects ORDER BY created_at DESC")]


@app.post("/api/projects", status_code=201)
def create_project(payload: ResearchProjectCreate):
    project_id, created = str(uuid4()), datetime.now(timezone.utc).isoformat()
    data = payload.model_dump()
    with db() as conn:
        conn.execute("INSERT INTO projects VALUES (?,?,?,?,?,?,?,?)",
                     (project_id, data["title"], data["domain"], data["objective"],
                      json.dumps(data["success_metrics"]), json.dumps(data["constraints"]), "draft", created))
    return {"id": project_id, **data, "status": "draft", "created_at": created}


@app.get("/api/projects/{project_id}")
def get_project(project_id: str):
    with db() as conn:
        row = conn.execute("SELECT * FROM projects WHERE id=?", (project_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Project not found")
    return decode_project(row)


@app.post("/api/projects/{project_id}/sources", status_code=201)
def create_source(project_id: str, payload: SourceCreate):
    require_project(project_id)
    data, source_id = payload.model_dump(mode="json"), str(uuid4())
    retrieved = datetime.now(timezone.utc).isoformat()
    with db() as conn:
        conn.execute("INSERT INTO sources VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                     (source_id, project_id, data["title"], data["source_type"], data["url"],
                      data["creator_or_publisher"], data["published_at"], data["license_or_access_basis"],
                      data["rights_status"], data["notes"], retrieved))
    return {"id": source_id, "project_id": project_id, **data, "retrieved_at": retrieved}


@app.get("/api/projects/{project_id}/sources")
def list_sources(project_id: str):
    require_project(project_id)
    with db() as conn:
        return [row_dict(r) for r in conn.execute(
            "SELECT * FROM sources WHERE project_id=? ORDER BY retrieved_at DESC", (project_id,))]


@app.post("/api/projects/{project_id}/observations", status_code=201)
def create_observation(project_id: str, payload: ObservationCreate):
    require_project(project_id)
    data, observation_id = payload.model_dump(), str(uuid4())
    created = datetime.now(timezone.utc).isoformat()
    with db() as conn:
        if data["source_id"] and not conn.execute(
            "SELECT 1 FROM sources WHERE id=? AND project_id=?", (data["source_id"], project_id)
        ).fetchone():
            raise HTTPException(422, "Source does not belong to this project")
        conn.execute("INSERT INTO observations VALUES (?,?,?,?,?,?,?,?)",
                     (observation_id, project_id, data["source_id"], data["claim"], data["location"],
                      data["extraction_method"], data["confidence"], created))
    return {"id": observation_id, "project_id": project_id, **data, "created_at": created}


@app.get("/api/projects/{project_id}/observations")
def list_observations(project_id: str):
    require_project(project_id)
    with db() as conn:
        return [row_dict(r) for r in conn.execute(
            "SELECT * FROM observations WHERE project_id=? ORDER BY created_at DESC", (project_id,))]


@app.get("/api/principles")
def list_principles(project_id: str | None = None):
    with db() as conn:
        query = "SELECT * FROM principles"
        args = ()
        if project_id:
            query += " WHERE project_id=?"
            args = (project_id,)
        rows = conn.execute(query + " ORDER BY created_at DESC", args).fetchall()
    fields = ("assumptions", "boundary_conditions", "counterexamples", "evidence_ids")
    result = []
    for row in rows:
        item = row_dict(row)
        for field in fields:
            item[field] = json.loads(item[field])
        result.append(item)
    return result


@app.post("/api/projects/{project_id}/principles", status_code=201)
def create_principle(project_id: str, payload: PrincipleCreate):
    require_project(project_id)
    data, principle_id = payload.model_dump(), str(uuid4())
    created = datetime.now(timezone.utc).isoformat()
    with db() as conn:
        conn.execute("INSERT INTO principles VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                     (principle_id, project_id, data["title"], data["statement"], data["mechanism"],
                      data["scope"], json.dumps(data["assumptions"]), json.dumps(data["boundary_conditions"]),
                      json.dumps(data["counterexamples"]), json.dumps(data["evidence_ids"]),
                      data["falsification_plan"], data["confidence"], data["status"].value, created))
    return {"id": principle_id, "project_id": project_id,
            **{**data, "status": data["status"].value}, "created_at": created}


@app.post("/api/projects/{project_id}/principles/{principle_id}/evidence", status_code=201)
def create_evidence(project_id: str, principle_id: str, payload: EvidenceCreate):
    require_project(project_id)
    evidence_id, created = str(uuid4()), datetime.now(timezone.utc).isoformat()
    with db() as conn:
        if not conn.execute("SELECT 1 FROM principles WHERE id=? AND project_id=?",
                             (principle_id, project_id)).fetchone():
            raise HTTPException(404, "Principle not found in this project")
        if not conn.execute("SELECT 1 FROM observations WHERE id=? AND project_id=?",
                             (payload.observation_id, project_id)).fetchone():
            raise HTTPException(422, "Observation not found in this project")
        data = payload.model_dump()
        conn.execute("INSERT INTO evidence VALUES (?,?,?,?,?,?,?)",
                     (evidence_id, project_id, principle_id, data["observation_id"],
                      data["relationship"], data["rationale"], created))
    return {"id": evidence_id, "project_id": project_id, "principle_id": principle_id,
            **data, "created_at": created}


@app.get("/api/projects/{project_id}/evidence")
def list_evidence(project_id: str):
    require_project(project_id)
    with db() as conn:
        return [row_dict(r) for r in conn.execute(
            "SELECT * FROM evidence WHERE project_id=? ORDER BY created_at DESC", (project_id,))]



@app.get("/api/adapters")
def list_adapters():
    return [
        {"id": "local-file-metadata", "name": "Local File Metadata Adapter", "version": "0.1.0",
         "modalities": ["text", "audio", "video", "image", "document", "code", "other"],
         "execution": "browser-metadata-only", "status": "available",
         "privacy": "File bytes stay in the browser; only name, MIME type, size and SHA-256 are sent to the local API.",
         "capabilities": ["metadata registration", "SHA-256 duplicate detection"]},
        {"id": "remote-search", "name": "Remote Search Adapters", "version": None,
         "modalities": ["web", "scholarly"], "execution": "remote", "status": "disabled",
         "privacy": "Not configured. No external search calls are made."},
        {"id": "llm-providers", "name": "LLM Providers", "version": None,
         "modalities": ["text", "multimodal"], "execution": "remote-or-local", "status": "not_configured",
         "privacy": "No model provider is connected."},
    ]


@app.post("/api/projects/{project_id}/ingestion-jobs", status_code=201)
def create_ingestion_job(project_id: str, payload: LocalFileMetadataCreate):
    require_project(project_id)
    data = payload.model_dump()
    now = datetime.now(timezone.utc).isoformat()
    job_id, source_id = str(uuid4()), str(uuid4())
    with db() as conn:
        duplicate = conn.execute(
            "SELECT id FROM ingestion_jobs WHERE project_id=? AND sha256=?",
            (project_id, data["sha256"].lower()),
        ).fetchone()
        if duplicate:
            raise HTTPException(409, "This file has already been registered in this project")
        conn.execute(
            "INSERT INTO sources VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (source_id, project_id, data["file_name"], "local_file_metadata", None, None, None,
             data["license_or_access_basis"], data["rights_status"],
             "Metadata only; file bytes were not uploaded to the API.", now),
        )
        conn.execute(
            "INSERT INTO ingestion_jobs VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (job_id, project_id, source_id, "local-file-metadata", data["file_name"],
             data["media_type"], data["byte_size"], data["sha256"].lower(), "completed", 100,
             "Metadata registered locally. File content was not uploaded or processed.", now, now),
        )
    return {"id": job_id, "project_id": project_id, "source_id": source_id,
            "adapter_id": "local-file-metadata", "status": "completed", "progress": 100,
            "message": "Metadata registered locally. File content was not uploaded or processed.",
            **data, "created_at": now, "updated_at": now}


@app.get("/api/projects/{project_id}/ingestion-jobs")
def list_ingestion_jobs(project_id: str):
    require_project(project_id)
    with db() as conn:
        return [row_dict(r) for r in conn.execute(
            "SELECT * FROM ingestion_jobs WHERE project_id=? ORDER BY created_at DESC", (project_id,))]
