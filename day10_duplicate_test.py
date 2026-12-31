from studybuddy.loaders import load_all
from studybuddy.kb import build_index

docs = load_all("data")

print("Building index first time...")
vector_store = build_index(docs)

first_count = vector_store._collection.count()
print("Chunks after first run:", first_count)

print("\nBuilding index second time...")
vector_store = build_index(docs)

second_count = vector_store._collection.count()
print("Chunks after second run:", second_count)

if first_count == second_count:
    print("\nSUCCESS: No duplicate chunks added!")
else:
    print("\nDuplicate chunks detected!")
