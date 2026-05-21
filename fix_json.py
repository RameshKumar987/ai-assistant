import json

with open('backend/data/dataset.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for item in data:
    if 'user_query' not in item:
        if 'Emergency' in item:
            item['user_query'] = item.pop('Emergency')
        elif 'query' in item:
            item['user_query'] = item.pop('query')

with open('backend/data/dataset.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2)

print("Dataset fixed.")
