
=======
# Pixegami Todo API Testing with Pytest

This project is a set of automated tests written in Python using `pytest` to interact with the [Pixegami Todo API](https://todo.pixegami.io/). The goal is to test the core functionality of a REST API that allows users to create, update, list, and delete todo tasks.

These tests are designed based on the tutorial by **Kailash Palkar** on YouTube:
📺 [API Testing using Python and Pytest | Rest API Automation Testing Tutorial](https://www.youtube.com/watch?v=7dgQRVqF1N0)

---

## 📌 Features Tested

This test suite covers the following API endpoints:

- ✅ **Create Task** – `PUT /create-task`
- ✏️ **Update Task** – `PUT /update-task`
- 📄 **Get Task by ID** – `GET /get-task/{task_id}`
- 📋 **List Tasks by User ID** – `GET /list-tasks/{user_id}`
- ❌ **Delete Task** – `DELETE /delete-task/{task_id}`

Each of these operations is tested for correct status codes and response payloads to ensure the API works as expected.

---

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **Test Framework**: Pytest
- **HTTP Requests**: Python `requests` library

---

## 📁 Project Structure

```bash
.
├── test_pixegami_api.py  # Main test file
├── requirements.txt      # Dependencies
└── README.md             # Project documentation
>>>>>>> 80d1d71 (PYTEST_API_TESTS)
