import pytest
from httpx import AsyncClient

pytestmark = pytest.mark.asyncio


@pytest.mark.asyncio
async def test_create_answer_success(client: AsyncClient):
    q_response = await client.post("/questions/", json={"text": "Question for answer"})
    question_id = q_response.json()["id"]

    a_response = await client.post(
        f"/questions/{question_id}/answers/",
        json={"text": "This is a test answer.", "user_id": "tester"}
    )
    assert a_response.status_code == 200
    data = a_response.json()
    assert data["text"] == "This is a test answer."
    assert data["user_id"] == "tester"
    assert data["question_id"] == question_id


@pytest.mark.asyncio
async def test_create_answer_for_nonexistent_question(client: AsyncClient):
    response = await client.post(
        "/questions/999/answers/",
        json={"text": "Some answer", "user_id": "user1"}
    )
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_create_answer_validation_error(client: AsyncClient):
    q_response = await client.post("/questions/", json={"text": "A valid question"})
    question_id = q_response.json()["id"]

    response = await client.post(
        f"/questions/{question_id}/answers/",
        json={"text": "A valid answer", "user_id": ""}
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_get_answer_success(client: AsyncClient):
    q_response = await client.post("/questions/", json={"text": "Question for specific answer"})
    question_id = q_response.json()["id"]
    a_response = await client.post(
        f"/questions/{question_id}/answers/",
        json={"text": "A specific answer", "user_id": "finder"}
    )
    answer_id = a_response.json()["id"]

    get_response = await client.get(f"/answers/{answer_id}")
    assert get_response.status_code == 200
    data = get_response.json()
    assert data["id"] == answer_id
    assert data["text"] == "A specific answer"


@pytest.mark.asyncio
async def test_get_answer_not_found(client: AsyncClient):
    response = await client.get("/answers/999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_answer_success(client: AsyncClient):
    q_response = await client.post("/questions/", json={"text": "Question with two answers"})
    question_id = q_response.json()["id"]
    a1_response = await client.post(f"/questions/{question_id}/answers/", json={"text": "Answer 1", "user_id": "u1"})
    a2_response = await client.post(f"/questions/{question_id}/answers/", json={"text": "Answer 2 to delete", "user_id": "u2"})
    answer_to_delete_id = a2_response.json()["id"]

    delete_response = await client.delete(f"/answers/{answer_to_delete_id}")
    assert delete_response.status_code == 200

    get_deleted_response = await client.get(f"/answers/{answer_to_delete_id}")
    assert get_deleted_response.status_code == 404

    get_q_response = await client.get(f"/questions/{question_id}")
    assert get_q_response.status_code == 200
    data = get_q_response.json()
    assert len(data["answers"]) == 1
    assert data["answers"][0]["id"] == a1_response.json()["id"]


@pytest.mark.asyncio
async def test_delete_answer_not_found(client: AsyncClient):
    response = await client.delete("/answers/999")
    assert response.status_code == 404
