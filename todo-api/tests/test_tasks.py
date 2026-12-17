def test_list_tasks_empty(client): 
    response = client.get("/tasks")
    assert response.status_code == 200 
    assert response.get_json() == []
    
def test_create_task_success(client): 
    response = client.post("/tasks", json={"title": "Estudar python"})
    data = response.get_json()
    assert response.status_code == 201
    assert "id" in data 
    assert data["title"] == "Estudar python"
    assert data["done"] is False 



def test_create_task_invalid_payload(client): 
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 400  