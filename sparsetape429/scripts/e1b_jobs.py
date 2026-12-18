import sys, pickle
sys.dont_write_bytecode=True
S=pickle.load(open('/tmp/e1S.pkl','rb'))
jobs=[];hard=[]
for n,G in S:
    M=((1<<n)-1)//G
    if G<=n*M and G<=6e8: jobs.append((G,f"C {n} {G}"))
    elif n*M<G and n*M<=6e8: jobs.append((n*M,f"D {n} {M}"))
    else: hard.append((n,G))
jobs.sort()
for i in range(4):
    open(f'/tmp/jobs429_{i}.txt','w').write("\n".join(j[1] for j in jobs[i::4])+"\n")
pickle.dump(hard,open('/tmp/e1hard.pkl','wb'))
print(len(jobs),len(hard))
