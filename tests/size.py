import json
import MLSON.serializer

path = "testData/world-cities.json"

with open(path) as file:
    content = json.loads(file.read())

json_data = json.dumps(content)
lson_data, size = MLSON.serializer.serialyzer.serialize(content)

print(f"JSON length :", len(json_data))
print(f"LSON length :", len(lson_data))

print(f"LSON took {len(lson_data) / len(json_data) * 100:.2f}% of JSON's size")
