from fastapi.testclient import TestClient

from updse_api.main import app

client = TestClient(app)


def make_project():
    response = client.post("/api/projects", json={
        "title": "Test principle project", "domain": "Music",
        "objective": "Investigate rhythm perception and memory formation.",
        "success_metrics": ["replication"], "constraints": ["public sources only"]
    })
    assert response.status_code == 201
    return response.json()


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_dashboard_has_ten_stages_and_project():
    project = make_project()
    response = client.get("/api/dashboard")
    assert response.status_code == 200
    assert len(response.json()["stages"]) == 10
    assert project["id"] in [p["id"] for p in response.json()["projects"]]


def test_source_observation_principle_evidence_traceability():
    project = make_project()
    pid = project["id"]
    source = client.post(f"/api/projects/{pid}/sources", json={
        "title": "Open rhythm study", "source_type": "paper",
        "url": "https://example.org/rhythm", "license_or_access_basis": "Open access article",
        "rights_status": "open_access"
    })
    assert source.status_code == 201
    observation = client.post(f"/api/projects/{pid}/observations", json={
        "source_id": source.json()["id"], "claim": "Repeated rhythmic motifs improve recall in this study.",
        "extraction_method": "manual_review", "confidence": 0.7
    })
    assert observation.status_code == 201
    principle = client.post(f"/api/projects/{pid}/principles", json={
        "title": "Structured repetition", "statement": "Repeated motifs can support recall under bounded conditions.",
        "mechanism": "Predictable recurrence may reduce retrieval effort and reinforce encoding.",
        "scope": "The population and task represented by the cited study.",
        "falsification_plan": "Test against matched non-repeating patterns in a preregistered study.",
        "confidence": 0.45
    })
    assert principle.status_code == 201
    evidence = client.post(f"/api/projects/{pid}/principles/{principle.json()['id']}/evidence", json={
        "observation_id": observation.json()["id"], "relationship": "supports",
        "rationale": "The observation is consistent with the proposed mechanism."
    })
    assert evidence.status_code == 201
    assert client.get(f"/api/projects/{pid}/evidence").json()[0]["relationship"] == "supports"


def test_cross_project_source_link_is_rejected():
    first, second = make_project(), make_project()
    source = client.post(f"/api/projects/{first['id']}/sources", json={
        "title": "Source A", "source_type": "web", "license_or_access_basis": "Public page"
    }).json()
    response = client.post(f"/api/projects/{second['id']}/observations", json={
        "source_id": source["id"], "claim": "This is a sufficiently long claim.",
        "extraction_method": "manual", "confidence": 0.5
    })
    assert response.status_code == 422


def test_local_file_metadata_job_and_duplicate_detection():
    project = make_project()
    payload = {
        "file_name": "chapter-01.pdf", "media_type": "application/pdf", "byte_size": 12345,
        "sha256": "a" * 64, "license_or_access_basis": "User-provided file; rights to be confirmed",
        "rights_status": "to_be_verified"
    }
    response = client.post(f"/api/projects/{project['id']}/ingestion-jobs", json=payload)
    assert response.status_code == 201
    assert response.json()["status"] == "completed"
    assert "not uploaded" in response.json()["message"]
    duplicate = client.post(f"/api/projects/{project['id']}/ingestion-jobs", json=payload)
    assert duplicate.status_code == 409
    assert len(client.get(f"/api/projects/{project['id']}/ingestion-jobs").json()) == 1


def test_adapter_registry_marks_remote_tools_disabled():
    adapters = client.get("/api/adapters").json()
    assert next(a for a in adapters if a["id"] == "local-file-metadata")["status"] == "available"
    assert next(a for a in adapters if a["id"] == "remote-search")["status"] == "disabled"
