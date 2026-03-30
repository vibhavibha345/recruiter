candidates = [
    {"name": "A", "score": 85},
    {"name": "B", "score": 70}
]

ranked = sorted(candidates, key=lambda x: x["score"], reverse=True)
print(ranked)