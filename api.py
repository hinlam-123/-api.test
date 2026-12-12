import requests
url = 'https://jsonplaceholder.typicode.com/users/1'
response = requests.get(url, timeout=10)
print(response.text)

def get_user(user_id):
    url = f'https://jsonplaceholder.typicode.com/users/{user_id}'
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    return None


