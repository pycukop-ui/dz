f = open('q1', 'r', encoding='utf-8')
text = f.read()
print(text)
f.close()

f = open ('q2', 'w', encoding='utf-8')
text = 'новый текст'
f.write(text)
f.close()

f = open ('q2', 'a', encoding='utf-8')
text = '  мирслав'
f.write(text)
f.close()
