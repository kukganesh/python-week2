"""
#PROBLEM 1343  
def numOfSubarrays(arr, k, threshold):
    count = 0
    win_sum = sum(arr[:k])
    t_sum = threshold*k
    for i in range(len(arr) - k +1) :
        if win_sum >= t_sum :
            count += 1
        if i + k < len(arr) :
            win_sum += arr[i+k ] - arr[i]
    print(count)  

arr = [11,13,17,23,29,31,7,5,2,3]
k = 3
threshold = 5
numOfSubarrays(arr, k, threshold)
"""
#PROBLEM 3
def lengthOfLongestSubstring(s):
    
    max_l = 0
    k = len(s)
    left = 0
    seen = set()
    for right in range(left, k) :
        while s[right] in seen :
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_l = max(max_l,right - left + 1)
    return max_l
                    
 

             
print(lengthOfLongestSubstring("ancaacn"))

'''for i in range(k) :
        count = 0
        seen = set()
        for j in range(i,k) :
            if s[j] in seen :
                break
            else :
                count += 1
                seen.add(s[j])
        max_l = max(count, max_l) '''