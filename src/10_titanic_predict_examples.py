import requests

label_map = {
    0: "Did not survive",
    1: "Survived"
}

samples = [
    {
        "name": "Young male, 3rd class",
        "data": {
            "Pclass": 3,
            "Sex": "male",
            "Age": 22.0,
            "SibSp": 1,
            "Parch": 0,
            "Fare": 7.25,
            "Embarked": "S"
        }
    },
    {
        "name": "Adult female, 1st class",
        "data": {
            "Pclass": 1,
            "Sex": "female",
            "Age": 38.0,
            "SibSp": 1,
            "Parch": 0,
            "Fare": 71.2833,
            "Embarked": "C"
        }
    },
    {
        "name": "Child, 3rd class",
        "data": {
            "Pclass": 3,
            "Sex": "male",
            "Age": 4.0,
            "SibSp": 1,
            "Parch": 1,
            "Fare": 16.7,
            "Embarked": "S"
        }
    }
]

for sample in samples:
    response = requests.post(
        "http://127.0.0.1:5002/invocations",
        headers={"Content-Type": "application/json"},
        json={"dataframe_records": [sample["data"]]},
        timeout=10
    )

    pred = response.json()["predictions"][0]
    print(f'{sample["name"]}: {label_map[pred]} (raw={pred})')