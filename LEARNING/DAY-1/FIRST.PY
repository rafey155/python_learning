import requests #here we have imported a packages which we install using PIP pip

response = requests.get("https://api.github.com")
print(response.status_code)
