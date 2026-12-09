import json
import MLSON.serializer
import random


path = "testData/world-cities.json"

content = [
    {
        "id": i,
        "active": bool(i % 2),
        "score": round(random.uniform(0, 100), 4),
        "metrics": [random.randint(1, 10000) for _ in range(5)],
        "geo": {
            "lat": round(random.uniform(-90, 90), 6),
            "lng": round(random.uniform(-180, 180), 6),
        },
        "tag": f"item_{i % 500}",
    }
    for i in range(10)
]

json_data = json.dumps(content)
lson_data, size = MLSON.serializer.serialyzer.serialize(content)

print(f"JSON length :", len(json_data))
print(f"LSON length :", len(lson_data))

print(f"LSON took {len(lson_data) / len(json_data) * 100:.2f}% of JSON's size")

