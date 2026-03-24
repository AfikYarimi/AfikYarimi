import requests

def translate_from_en_to_he(msg):
    url = "https://google-translate113.p.rapidapi.com/api/v1/translator/json"
    payload = {
        "from": "auto",
        "to": "he",
        "json":
        {
            'message': msg
        }
    }
    headers = {
        "x-rapidapi-key": "1e26d78916mshcf6fd1eab5672a5p14b7cfjsnd5dbb20f34b8",
        "x-rapidapi-host": "google-translate113.p.rapidapi.com",
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    print(response.json()['trans']['message'])

def main():
    msg = 'Hi, how are you ? this is a test for you to check if you translate this to hebrew properly'
    translate_from_en_to_he(msg)

if __name__ == '__main__':
    main()
