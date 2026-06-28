def analyze_strings(s):
    if(s == ""):
        print("Empty string entered")
        return
    
    print("Length of String :", len(s))

    print("Reverse String :", s[::-1])

    vowels = "aeiou"
    count = 0

    for i in s.lower():
        if i in vowels:
            count += 1

    print("Number of vowels :", count)

    print("\nCharacter with  Positive and Negative Index :")

    for x in range(len(s)):
        print("Positive Index :", x, "Negative Index :", x - len(s), "Character :", s[x])

str1 = input("Enter a string :")
analyze_strings(str1)