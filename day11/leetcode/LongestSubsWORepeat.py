s = "abcabcbb"
k = len(s) 
seen = set()
left = 0
max_l = 0
for right in range(left,k) :
    while s[right] in seen:
        seen.remove(s[left])
        left += 1
    seen.add(s[right])
    if max_l < (right - left + 1) :
        max_l = right - left + 1

print(max_l)