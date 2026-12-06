import requests
import sys
import json
import tabulate

if len(sys.argv) == 2 :
    try :    
        response = requests.get("https://api.github.com/users/"+sys.argv[1]+"/repos", timeout=10)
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
#r = json.dumps(response.json(), indent=2)
#print(r)
r = response.json()
if len(r) == 0:
    sys.exit("No public Repos")
print(f"{len(r)} public repos found")
repo = []

for i in r :
    repo.append([i["name"],i["language"],i["stargazers_count"]])

headers = ["name", "language", "stars"]
repo.sort(key=lambda x:x[2], reverse=True)
table = tabulate.tabulate(repo[:5], headers=headers, tablefmt='grid')
print(table)