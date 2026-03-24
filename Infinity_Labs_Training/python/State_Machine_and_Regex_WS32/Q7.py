import re

sentence = 'how much wood would a woodchuck chuck if a woodchuck could chuck wood?'
pattern = r'\b \b'
a = re.split(pattern, sentence)
print(a)