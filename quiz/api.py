import requests

API_URL = "http://opentdb.com/api.php"

def fetch_questions(amount=10, category=None, difficulty=None, type=None):
    params = {
        "amount": amount,
        "category": category,
        "difficulty": difficulty,
        "type": type
    }
    response = requests.get(API_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        return data['results']
    else:
        print("Failed to fetch questions from the API.")
        return []

