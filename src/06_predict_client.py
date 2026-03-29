import requests

label_map = {
    0: "setosa",
    1: "versicolor",
    2: "virginica"
}

sample = [[5.1, 3.5, 1.4, 0.2]]

response = requests.post(
    "http://127.0.0.1:5001/invocations",
    headers={"Content-Type": "application/json"},
    json={"inputs": sample}
)

result = response.json()
pred = result["predictions"][0]

print("Raw response:", result)
print("Predicted class ID:", pred)
print("Predicted flower:", label_map[pred])