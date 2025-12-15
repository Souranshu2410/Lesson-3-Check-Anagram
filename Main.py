#Function to count the frequency of each character in a string
def frequency(s):
    #Creating a dictionary to store the frequency of each character
    s = s.lower() #Ignoring case
    d = {}
    for i in range(len(s)):
        #Checking if the character is already in the dictionary
        if s[i] in d.keys():
            d[s[i]] += 1
        else:
            d[s[i]] = 1
    return d

#Function to check anagram strings
def checkAnagrams(s1, s2):
    d_s1 = frequency(s1)
    d_s2 = frequency(s2)
    #Checking the count of each character
    if d_s1 == d_s2:
        return True
    else:
        return False
    

#Driver code
inp1 = input("Enter String 1: ")
inp2 = input("Enter String 2: ")
print(checkAnagrams(inp1, inp2))