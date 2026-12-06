import requests
import json
import sys
if len(sys.argv) == 2:
    try :
        response = requests.get("https://api.github.com/users/" + sys.argv[1], timeout=10)
    except requests.exceptions.RequestException :
        sys.exit("Check your internet connection")
else :
    sys.exit("Usage: py github_user.py <userName>")
s = response.status_code
if s == 404 :
    sys.exit("Error 404 User Not found")
elif s == 500 :
    sys.exit("Error 500 Internal Server Error")
elif s == 200 :
    print("200 response successful")
else :
    sys.exit(f"request failed {s}")
#print(json.dumps(response.json(), indent=2))
r = response.json()
print(f"UserName: {r['login']}")
print(f"No of public repos: {r['public_repos']}")
print(f"No of followers: {r['followers']}")