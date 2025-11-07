import requests


def get_posts():
    URL = "https://jsonplaceholder.typicode.com/posts"
    try:
        response = requests.get(URL)
        if response.status_code == 200:
            posts = response.json()

            for i, post in enumerate(posts[:5]):
                print(f"Пост № {i + 1}")
                print(f"Заголовок: {post["title"]}")
                print(f"Текст: {post["body"]}\n")
        elif response.status_code == 400:
            print("Ошибка 400: некорректный запрос")
        elif response.status_code == 404:
            print("Ошибка 404: ресурс не найден")
        elif response.status_code >= 500:
            print(f"Ошибка сервера: {response.status_code}")
        else:
            print(f"Ошибка {response.status_code}")
    except requests.exceptions.Timeout:
        print("Ошибка: превышено время ожидания")
    except requests.exceptions.ConnectionError:
        print("Ошибка: не удалось подключиться к серверу")
    except requests.exceptions.RequestException as err:
        print("Ошибка при выполнении запроса: ", err)
        
if __name__ == "__main__":
    get_posts()