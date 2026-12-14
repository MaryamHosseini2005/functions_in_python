
def count_vowel(text):
    vowels ="AUIOEaeuio"
    count = 0
    
    for char in text:
        if char in vowels:
            count+=1
    return count

str_user = str(input("Enetr your name:"))
result = count_vowel(str_user)
print(result)