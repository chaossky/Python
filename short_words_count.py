def find_short(s):
    # your code here
    return min(len(word) for word in s.split()) # l: shortest word length

print(find_short("bitcoin take over the world maybe who knows perhaps"))