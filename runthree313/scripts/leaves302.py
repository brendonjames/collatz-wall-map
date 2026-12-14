import sys, re; sys.path.insert(0,'/tmp/b313'); import r3engine as E
RAW='/mnt/project-files/runthree313/raw'
leaves=[]
for line in open('/mnt/project-files/carrydeficit302/raw/E1.txt'):
    m=re.match(r'\s+open (\d+) ([01]+)\s*$', line)
    if m: leaves.append(m.group(2))
# first block (R=3) only: lines up to the R = 4 section
txt=open('/mnt/project-files/carrydeficit302/raw/E1.txt').read()
r3=txt.split('## R = 4')[0] if '## R = 4' in txt else txt
leaves=[m.group(2) for m in re.finditer(r'open (\d+) ([01]+)', r3)]
out=[]
SIG=[1,-1,1,-1,1]
for L in leaves:
    bits=tuple(int(c) for c in L); Es=E.boundaries(list(bits)); c=len(Es)
    if bits[:7]==(1,1,1,0,0,1,0): out.append(f'{L}: PROVED dead (one-pair n = 8 ghost, (193, 257) ping-pong)'); continue
    if c==0:
        out.append(f'{L}: all-ones prefix, covered by the all-ones fold (P0.2)'); continue
    ns,mod=E.nclass(bits); st={}
    alive,surv=E.sieve(Es,SIG[c:],ns,mod,stats=st)
    out.append(f'{L}: {"ALIVE" if alive else "DEAD"}  stage survivors {dict((k,v[0]) for k,v in st.items())}')
    print(out[-1],flush=True)
open(f'{RAW}/P0_leaves302.txt','w').write(f'# Build 302 R = 3 open leaves ({len(leaves)}) against the Build 313 coset lens\n'+'\n'.join(out)+'\n')
print(len(leaves))
