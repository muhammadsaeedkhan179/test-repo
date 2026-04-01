from pathlib import Path
import re

raw=Path('MasterPlayerFileGradeLevel.ppl').read_bytes()
rec_size=256
num=len(raw)//rec_size
print('num',num,'total bytes',len(raw))

# print first 5 record parses
for i in range(6):
    rec=raw[i*rec_size:(i+1)*rec_size]
    printable=rec.split(b'\x00')[0]
    # fallback in record i 0 has PLAYERXX then name etc
    name=printable.decode('ascii',errors='ignore')
    print(f'{i:4d}: {name!r}    (len {len(name)})')

# check some record boundaries with known name positions around 11 etc
for i in [256,512,768,1024,2048,4096,8192]:
    if i<len(raw):
        print('offset',hex(i), raw[i:i+32])

# inspect first record bytes 0-64 for some int fields etc
r=raw[:256]
print('first record hex chunk', r[:64].hex())
print('ascii first 64', ''.join(chr(c) if 32<=c<127 else '.' for c in r[:64]))
