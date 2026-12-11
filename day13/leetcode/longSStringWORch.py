s = " "
left = 0
seen = set()
maxL = 0
for right in range(len(s)) :
    while s[right] in seen :
        print("before poping",seen)
        seen.remove(s[left])
        print("after popping",seen)
        left += 1
    seen.add(s[right])
    print("after adding",seen)
    maxL = max(maxL, right - left + 1)
print(maxL)