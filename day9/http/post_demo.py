import requests
import json
import sys


try :
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    responsePost = requests.post("https://jsonplaceholder.typicode.com/posts", json ={"title": "tea", "body": "20.5", "userId": 1}
    , timeout=10 )

except requests.exceptions.RequestException :
    sys.exit("Check your internet connection")
s = response.status_code
if s == 404 :
    print("Error 404 Not found")
elif s == 500 :
    print("Error 500 Internal Server Error")
elif s == 200 :
    print("200 response successful")
    r = json.dumps(response.json(), indent=2)
    print(r)
else :
    print(f"request failed {s}")


sp = responsePost.status_code
if sp == 404 :
    sys.exit("Error 404 Not found")
elif sp == 500 :
    sys.exit("Error 500 Internal Server Error")
elif sp == 201 :
    print("201 response successful") 
else :
    sys.exit(f"request failed {sp}")
print(responsePost.status_code)
rp = json.dumps(responsePost.json(), indent = 2)
print(rp)

