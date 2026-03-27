import pytest
from httpx import AsyncClient


@pytest.mark.asyncio
async def test_create_log_requires_owned_project(async_client: AsyncClient, auth_headers, other_project):
    response = await async_client.post(
        "/api/v1/logs/",
        headers=auth_headers,
        json={
            "source": "app",
            "level": "ERROR",
            "content": "Unauthorized log write attempt",
            "project_id": other_project.id,
        },
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_list_logs_requires_owned_project(async_client: AsyncClient, auth_headers, other_project):
    response = await async_client.get(
        f"/api/v1/logs/project/{other_project.id}",
        headers=auth_headers,
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_upload_logs_requires_owned_project(async_client: AsyncClient, auth_headers, other_project):
    response = await async_client.post(
        "/api/v1/logs/upload",
        headers=auth_headers,
        json={
            "content": "2024-01-01 ERROR unauthorized project upload",
            "source": "manual-upload",
            "project_id": other_project.id,
        },
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_upload_file_persists_log_entry(async_client: AsyncClient, auth_headers, test_project):
    file_content = b"2024-01-01 ERROR CrashLoopBackOff detected in web pod"
    response = await async_client.post(
        "/api/v1/logs/upload-file",
        headers=auth_headers,
        files={"file": ("app.log", file_content, "text/plain")},
        data={"project_id": str(test_project.id)},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["chunks_indexed"] >= 1
    assert data["source"] == "app.log"

    list_response = await async_client.get(
        f"/api/v1/logs/project/{test_project.id}",
        headers=auth_headers,
    )
    assert list_response.status_code == 200
    logs = list_response.json()
    assert any(log["source"] == "app.log" and log["indexed"] is True for log in logs)
