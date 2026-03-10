import re

with open('congrats.png','rb') as f:
    data=f.read()

for m in re.finditer(br'[ -~]{3,}', data):
    s=m.group().decode('latin1')
    if 'bcmpda' in s or 'congrats' in s:
        print('found string:', s)
