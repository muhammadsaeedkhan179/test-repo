from pathlib import Path
p=Path('MasterPlayerFileGradeLevel.ppl')
print('exists', p.exists(), 'size', p.stat().st_size)
with open(p,'rb') as f:
    b=f.read(256)
out = '\n'.join([
    f"exists {p.exists()} size {p.stat().st_size}",
    f"repr first32: {repr(b[:32])}",
    f"hex first32: {b[:32].hex()}",
    f"repr first128: {repr(b[:128])}",
    f"hex first128: {b[:128].hex()}"
])
with open('inspect_output.txt', 'w', encoding='utf-8') as out_f:
    out_f.write(out)
print('Wrote inspect_output.txt')
