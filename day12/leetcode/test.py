'''word1 = "abcd"
word2 = "pq"
k = 0
l = 0
combined = ""
count = 0
while True:
    if count % 2 == 0:
        if k < len(word1) :
            combined += word1[k]
            k += 1
    else :
        if l < len(word2) :
            combined += word2[l]
            l += 1
    count += 1
    if (k >= len(word1) and l >= len(word2)):
        break
print(combined)
'''
import sys
s1 = "adc"
s2 = "dcda"
s1 = sorted(s1)
window = s2[:len(s1)]
w = window 
if sorted(w) == s1:
    sys.exit("True")
print(window)
for i in s2[len(s1):] :
    window = window[1:]
    window += i
    print(window)
    w = window
    if sorted(w) == s1:
        sys.exit("True")

sys.exit("False")