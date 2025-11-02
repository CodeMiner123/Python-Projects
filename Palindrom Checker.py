def isPalindrome(x):
    testcase1 = ""
    testcase2 = ""
    l1 = []
    l2 = []
    x = input("Give your input: ")
    for i in x:
        l1.append(i)                
    for i in l1:                    
        testcase1 += i
    l1.reverse()
    for i in l1:
        l2.append(i)
    for i in l2:
        testcase2 += i

    if testcase1 == testcase2:
        print("It is Palindrome")
    else:
        print("It is not Palindrome")

isPalindrome(1234)
    