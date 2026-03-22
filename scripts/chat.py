import requests

API_URL = "http://127.0.0.1:8000/ask"

while True:
    q = input("\nYou: ")

    if q.lower() in ["exit", "quit"]:
        break

    res = requests.post(API_URL, json={"question": q}).json()

    print("\nBot:", res["answer"])
    print("\nSources:")
    for s in res["sources"]:
        print(f"- {s}")