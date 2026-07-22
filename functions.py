def greet (name):
    print ("hello," +name+ ".goodmorning!")
    greet('penguin')


def absoulute_value(num):

    if num >=0:
        return num
    else:
        return -num
    

print ("absoulute value of 89:", absoulute_value (89))

print ("absoulute value of 189:", absoulute_value (189))



def isPalindrome(string):
    left_pos=0
    right_pos=len(string) - 1

    while right_pos>= left_pos:
      if not string [left_pos]==string[right_pos]:
        return False
      left_pos +=1
      right_pos -=1
    return True

print("is this a palindrome?")
print(isPalindrome('malayalam'))

