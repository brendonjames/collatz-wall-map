"""Build 526 planted controls: 4- and 5-copy weight-10 identities on 423's states, built with 454's own plant() recipe
(the function is read from plant454.py as text and executed privately; 454's module-level script part is not run).
usage: plant526.py OUT.json"""
import sys, json
src = open('/mnt/project-files/twobit10split_454/scripts/plant454.py').read()
src = src.split("d = json.load(")[0]
NS = {}; exec(compile(src, 'plant454.py', 'exec'), NS); plant = NS['plant']
d = json.load(open('/mnt/project-files/twobit10_423/raw/E1_w10_main.txt.json'))
pick = [(4, [0, 1, 2, 4]), (0, [0, 2, 3, 6]), (0, [0, 2, 3, 4, 6]), (4, [0, 1, 2, 4, 6])]
out = []
for si, lifted in pick:
    st = d['states'][si]; F = st[3]; E = st[1]; X = None
    for sd in range(1, 400):
        X, tt = plant(F, E, lifted, sd)
        if X: break
    assert X, ('no plant', si, lifted)
    Y = sorted(F[k] for k in lifted)
    out.append([st[0], E, st[2], F, X, tt]); print('plant state', si, 'F', F, 'lifted slots', lifted, 'Y', Y, 'seed', sd, 't', tt)
json.dump({'levels': d['levels'], 'states': out}, open(sys.argv[1], 'w'))
