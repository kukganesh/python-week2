s = "((("

def validParenthisis(s) :
    pairs = {")" : "(", "}" : "{", "]" : "["}
    s_arr = []
    for i in s :
        if i in pairs.values() :
            s_arr.append(i)
        if i in pairs :
            if s_arr and s_arr[-1] == pairs[i] :
                s_arr.pop()
            else :
                return False
    
    return len(s_arr) == 0

if validParenthisis(s) :
    print("Valid")
else :
    print("Invalid")