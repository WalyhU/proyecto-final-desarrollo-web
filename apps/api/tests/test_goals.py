"""Test goal endpoints"""

from datetime import date, timedelta


def test_create_goal(client, auth_headers):
    """Test creating a goal"""
    response = client.post(
        "/api/v1/goals",
        headers=auth_headers,
        json={
            "title": "Learn Python",
            "description": "Master Python programming",
            "domain": "Programming",
            "level": "beginner",
            "weekly_hours": 10,
            "deadline": str(date.today() + timedelta(weeks=12)),
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Learn Python"
    assert data["level"] == "beginner"


def test_list_goals(client, auth_headers):
    """Test listing goals"""
    # Create a goal first
    client.post(
        "/api/v1/goals",
        headers=auth_headers,
        json={
            "title": "Test Goal",
            "level": "intermediate",
        }
    )
    
    response = client.get("/api/v1/goals", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1


def test_get_goal(client, auth_headers):
    """Test getting a specific goal"""
    # Create goal
    create_response = client.post(
        "/api/v1/goals",
        headers=auth_headers,
        json={"title": "Test Goal", "level": "beginner"}
    )
    goal_id = create_response.json()["id"]
    
    # Get goal
    response = client.get(f"/api/v1/goals/{goal_id}", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == goal_id
    assert data["title"] == "Test Goal"


def test_get_nonexistent_goal(client, auth_headers):
    """Test getting a goal that doesn't exist"""
    response = client.get("/api/v1/goals/99999", headers=auth_headers)
    assert response.status_code == 404

