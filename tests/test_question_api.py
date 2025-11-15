import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio


@pytest.mark.asyncio
async def test_create_question_success(client: AsyncClient):
    response = await client.post("/questions/", json={"text": "What is unit testing?"})
    assert response.status_code == 201
    data = response.json()
    assert data["text"] == "What is unit testing?"
    assert "id" in data
    assert "answers" in data and data["answers"] == []


@pytest.mark.asyncio
async def test_create_question_validation_error(client: AsyncClient):
    response = await client.post("/questions/", json={"text": ""})
    assert response.status_code == 422  # Unprocessable Entity


@pytest.mark.asyncio
async def test_get_question_success(client: AsyncClient):
    create_response = await client.post("/questions/", json={"text": "What is FastAPI?"})
    assert create_response.status_code == 201
    question_id = create_response.json()["id"]

    get_response = await client.get(f"/questions/{question_id}")
    assert get_response.status_code == 200
    data = get_response.json()
    assert data["id"] == question_id
    assert data["text"] == "What is FastAPI?"


@pytest.mark.asyncio
async def test_get_question_not_found(client: AsyncClient):
    """Тест получения несуществующего вопроса."""
    response = await client.get("/questions/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_get_all_questions(client: AsyncClient):
    await client.post("/questions/", json={"text": "First Question"})
    await client.post("/questions/", json={"text": "Second Question"})

    response = await client.get("/questions/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 2
    assert "First Question" in [q["text"] for q in data]
    assert "Second Question" in [q["text"] for q in data]

@pytest.mark.asyncio
async def test_delete_question_success(client: AsyncClient):
    create_response = await client.post("/questions/", json={"text": "To be deleted"})
    question_id = create_response.json()["id"]

    delete_response = await client.delete(f"/questions/{question_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["id"] == question_id

    get_response = await client.get(f"/questions/{question_id}")
    assert get_response.status_code == 404


@pytest.mark.asyncio
async def test_delete_question_not_found(client: AsyncClient):
    response = await client.delete("/questions/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_question_cascades(client: AsyncClient):
    q_response = await client.post("/questions/", json={"text": "Question to be deleted with cascade"})
    assert q_response.status_code == 201
    question_id = q_response.json()["id"]

    a_response = await client.post(
        f"/questions/{question_id}/answers/",
        json={"text": "Answer to be deleted with cascade", "user_id": "user-abc"}
    )
    assert a_response.status_code == 200
    answer_id = a_response.json()["id"]

    delete_q_response = await client.delete(f"/questions/{question_id}")
    assert delete_q_response.status_code == 200

    get_q_after_delete = await client.get(f"/questions/{question_id}")
    assert get_q_after_delete.status_code == 404

    get_a_after_delete = await client.get(f"/answers/{answer_id}")
    assert get_a_after_delete.status_code == 404
