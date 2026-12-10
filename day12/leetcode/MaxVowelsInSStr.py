s = "weallloveyou"
k = 7
vowels = "aeiou"
left = 0
current = 0
for ch in s[:k] :
    if ch in vowels :
        current += 1
maxCount = current
print(maxCount)
for right in range(k,len(s)) :
    if s[right - k] in vowels :
       
        current -= 1
        print("removed",s[k - right],current)
        
    if s[right] in vowels :
        current += 1
        print("added",s[right],current)

    print(s[k - right:right])
    maxCount = max(maxCount,current)
print("MAX",maxCount)