import requests
import uuid

Endpoint = "https://todo.pixegami.io/"

def test_create_task():
    payload = new_task_payload()
    response = create_task(payload)
    assert response.status_code == 200
    data = response.json()
    #print(data)

    task_id = data["task"]["task_id"]
    get_task_response = get_task(task_id)
    data1 = get_task_response.json()
    #print(data1)
    assert data1["content"] == payload["content"]
    assert data1["user_id"] == payload["user_id"]

def test_update_task():
    #create a task
    payload = new_task_payload()
    response = create_task(payload)
    #print(response.json())
    task_id = response.json()["task"]["task_id"]

    #update a task
    new_payload = {
        "content": "updated_content",
        "user_id": payload["user_id"],
        "task_id": task_id,
        "is_done": True
    }
    
    #call update task API endpoint
    update_task_response = update_task(new_payload)
    #print(update_task_response.json())
    assert update_task_response.status_code == 200

    #get and validate the payload
    get_new_response = get_task(task_id)
    get_new_data = get_new_response.json()
    #print(get_new_data)
    assert get_new_data["content"] == new_payload["content"]
    assert get_new_data["is_done"] == new_payload["is_done"]

def test_list_tasks():
    n=3
    payload = new_task_payload()
    for i in range(n):
        response = create_task(payload)
        assert response.status_code == 200
    user_id = payload["user_id"]
    list_task_response = list_tasks(user_id)
    assert list_task_response.status_code == 200
    #print(list_task_response.json())

    data = list_task_response.json()
    l=len(data["tasks"])
    assert l == n

def test_delete_task():
    payload = new_task_payload()
    response = create_task(payload)
    data = response.json()
    task_id = data["task"]["task_id"]

    delete_response = delete_task(task_id)
    assert delete_response.status_code == 200

    get_response = get_task(task_id)
    assert get_response.status_code == 404


def create_task(payload):
    return requests.put(Endpoint + "/create-task", json = payload)

def update_task(payload):
    return requests.put(Endpoint + "/update-task", json = payload)

def get_task(task_id):
    return requests.get(Endpoint + f'/get-task/{task_id}')

def list_tasks(user_id):
    return requests.get(Endpoint + f'/list-tasks/{user_id}')

def delete_task(task_id):
    return requests.delete(Endpoint + f'/delete-task/{task_id}')
    
def new_task_payload():
    user_id = f"test_user_{uuid.uuid4().hex}"
    content = f"content_{uuid.uuid4().hex}"

    #print(f"Creating task for user {user_id} and content {content}")

    return {
        "content": content,
        "user_id": user_id,
        "is_done": False
    }


