from pathlib import Path
raw=Path('MasterPlayerFileGradeLevel.ppl').read_bytes()
rec_size=256
for i in range(1,8):
    rec=raw[i*rec_size:(i+1)*rec_size]
    name_bytes=rec.split(b'\x00')[0]
    name=name_bytes.decode('ascii',errors='ignore')
    start=len(name_bytes)+1
    print('---', i, name, 'start', start)
    payload=rec[start:start+40]
    print(' payload hex', payload.hex())
    print(' payload ints', [int.from_bytes(payload[j:j+2],'little') for j in range(0,40,2)])

