strs = ["eat","tea","tan","ate","nat","bat"]
group = {}
for i in strs :
    key = "".join(sorted(i))
    if key in group :
        group[key].append(i)
    else :
        group[key] = [i]

print(list(group.values()))