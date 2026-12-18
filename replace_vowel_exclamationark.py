
def replace_vowels(s: str) -> str:
    vowels = "aeiouAEIOU"
    result = ""
    for ch in s:
        if ch in vowels:
            result += "!"
        else:
            result += ch
    return result
    
print(replace_vowels("Hello"))
print(replace_vowels("Look at the sky!!!"))
