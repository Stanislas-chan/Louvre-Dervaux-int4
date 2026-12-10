import json

def _read_characters (file_name):
    with open(file_name, 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(data)

    t1 = []
    for elem in data:
        t1.append((elem['code'], data['name'], data['role']))

    return t1

print(_read_characters('./data/visitors.json'))