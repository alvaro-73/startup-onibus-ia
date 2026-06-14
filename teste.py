import requests

resposta = requests.post(
    "http://localhost:5000/prever",
    json={
        "lat": -4.1816,
        "lng": -38.4593
    }
)

print(resposta.json())