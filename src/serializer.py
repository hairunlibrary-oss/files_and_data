import json

data = {
    'id': 1221,
    'name': 'Hairun',
    'skill': ('math', 'programming', 'statistic', 'electric')
}

json_data = json.dumps(data)


print(f"Json: {json_data}")
print(f"Json Load: {json.loads(json_data)}")
