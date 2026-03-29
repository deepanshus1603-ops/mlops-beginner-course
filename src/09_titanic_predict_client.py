import requests

label_map = {
    0: "Did not survive",
    1: "Survived"
}

sample_passenger = [{
    "Pclass": 3,
    "Sex": "male",
    "Age": 22.0,
    "SibSp": 1,
    "Parch": 0,
    "Fare": 7.25,
    "Embarked": "S"
}]

response = requests.post(
    "http://127.0.0.1:5002/invocations",
    headers={"Content-Type": "application/json"},
    json={"dataframe_records": sample_passenger},
    timeout=10
)

print("Status code:", response.status_code)
print("Raw response:", response.text)

if response.ok:
    pred = response.json()["predictions"][0]
    print("Prediction:", pred)
    print("Meaning:", label_map[pred])