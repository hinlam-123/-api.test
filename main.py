import api
import storage

data = api.get_user(1)

if data is not None:
    storage.save_file("user.json", data)

    content = storage.read_file("user.json")

    print(content)