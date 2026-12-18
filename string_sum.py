import string
def high(x):
    # alphabet_values={chr(i):i-64 for i in range(97,123)}
    alphabet_values={letter:idx+1 for idx,letter in enumerate(string.ascii_lowercase)}
    sentence=x
    words=sentence.split()
    word_sums={}
    for word in words:
        total=sum(alphabet_values[char] for char in word if char in alphabet_values)
        word_sums[word]=total
        
    max_word=None
    max_value=-1
    
    for word in words:
        if word_sums[word]>max_value:
            max_value=word_sums[word]
            max_word=word
            
    return max_word
    
print(high("hello world nice to meet you"))

"""
    def high(x):
        return max(x.split(), key=lambda k: sum(ord(c) - 96 for c in k))
    
    
"""

