from pathlib import Path
p=Path('MasterPlayerFileGradeLevel.ppl')
raw=p.read_bytes()
for pat in [b'PLAYERXX', b'PLAYER', b'PLAYER00', b'PLAYER01', b'PLAYER02']:
    idxs=[i for i in range(len(raw)) if raw.startswith(pat,i)]
    print(pat.decode('ascii'), 'count', len(idxs), 'first', idxs[:10])
    if len(idxs)>1:
        print('gaps', sorted(set(idxs[i+1]-idxs[i] for i in range(len(idxs)-1)))[:20])

print('count',len(idxs), 'first', idxs[:10])
print('gaps', sorted(set(idxs[i+1]-idxs[i] for i in range(len(idxs)-1)))[:20])
