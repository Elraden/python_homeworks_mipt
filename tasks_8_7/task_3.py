import requests


def create_post():
    URL = "https://jsonplaceholder.typicode.com/posts"

    new_post = {
        "title": "Тестовый пост",
        "body": "Мой тестовый пост",
        "userId": 1
    }

    try:
        response = requests.post(URL, new_post, timeout=5)

        if response.status_code == 201:
            data = response.json()
            print("Пост создан!")
            print("ID:", data.get("id"))
            print("Body:", data)

        elif response.status_code == 400:
            print("Ошибка 400: неверные данные")
        elif response.status_code == 404:
            print("Ошибка 404: ресурс не найден.")
        else:
            print(f"Ошибка: {response.status_code}")

    except requests.exceptions.Timeout:
        print("Ошибка: превышено время ожидания ответа.")
    except requests.exceptions.ConnectionError:
        print("Ошибка: не удалось подключиться к серверу.")
    except requests.exceptions.RequestException as e:
        print("Произошла ошибка при выполнении запроса:", e)

if __name__ == "__main__":
    create_post()