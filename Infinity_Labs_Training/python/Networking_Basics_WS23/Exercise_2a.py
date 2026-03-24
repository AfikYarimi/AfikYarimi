import requests

url = "https://google-translate113.p.rapidapi.com/api/v1/translator/json"

payload = {
	"from": "auto",
	"to": "vi",
	"protected_paths": ["extra.last_comment.author"],
	"common_protected_paths": ["image"],
	"json": {
		"title": "The Importance of Regular Exercise",
		"author": "John Doe",
		"rate": 4.2999,
		"extra": {
			"image": "hello.jpg",
			"comment_counts": 10,
			"last_comment": {
				"author": "not be translated",
				"short_text": "Hi thank for your post... We need more information"
			}
		}
	}
}
headers = {
	"x-rapidapi-key": "1e26d78916mshcf6fd1eab5672a5p14b7cfjsnd5dbb20f34b8",
	"x-rapidapi-host": "google-translate113.p.rapidapi.com",
	"Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)

print(response.json())

url = "https://google-translate113.p.rapidapi.com/api/v1/translator/support-languages"

headers = {
	"x-rapidapi-key": "1e26d78916mshcf6fd1eab5672a5p14b7cfjsnd5dbb20f34b8",
	"x-rapidapi-host": "google-translate113.p.rapidapi.com"
}

response = requests.get(url, headers=headers)

print(response.json())
print(response.json()[192])
# for i, language in enumerate(response.json()):
#     print(f'{i} - {language}')