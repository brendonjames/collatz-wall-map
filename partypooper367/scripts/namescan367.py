# Build 367 name scanner: person-named labels outside backticks (the 335 list plus the campaign's longer list).
import re, sys
PAT = re.compile(r'collatz|lipschitz|haar|cauchy|boolean|m[oö]bius|lyndon|hensel|terras|lagarias|lyapunov|markov|fourier|cantor|walsh|hadamard|gibbs|perron|frobenius|h[oö]lder|galois|minkowski|fermat|euler|gauss|chinese|bernoulli|stirling|chernoff|mahler|bezout|farkas|stiemke|gordan|bruijn|bland|szpiro|frey|subspace|roth|vojta|dimitrov|tijdeman|baker|khinchin|liouville|dirichlet|wieferich|pollard|masser|oesterl|arakelov|shtuka|erd[oő]s|mersenne|wronski|postnikov|riemann|weil|abel|hilbert|noether|kummer|legendre|jacobi|lagrange|newton|pell|zsigmondy|bang|catalan|mihailescu|pillai|siegel|thue|schmidt|evertse|gelfond|nagell|lucas|lehmer|fibonacci', re.I)
OK_WORDS = re.compile(r'\b(abelian|bangs?|banging|abel(?=ing))\b', re.I)
def scan(path):
    t = open(path).read()
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    t = re.sub(r'`[^`\n]*`', '', t)
    hits = []
    for ln, line in enumerate(t.splitlines(), 1):
        for m in PAT.finditer(line):
            w = line[max(0, m.start() - 12): m.end() + 12]
            # whole-word check for short stems that live inside ordinary words
            word = re.search(r'\w*' + re.escape(m.group(0)) + r'\w*', line[max(0, m.start() - 20): m.end() + 20], re.I).group(0)
            if m.group(0).lower() in ('bang', 'abel', 'weil', 'pell', 'roth', 'bland', 'haar', 'lucas', 'baker') and word.lower() != m.group(0).lower() and not word.lower().startswith(m.group(0).lower() + "'"):
                continue
            hits.append((ln, word, w.strip()))
    return hits
if __name__ == '__main__':
    tot = 0
    for p in sys.argv[1:]:
        h = scan(p); tot += len(h)
        print(f'{p}: {len(h)} hits' + ''.join(f'\n   line {ln}: {wd!r} in ...{ctx}...' for ln, wd, ctx in h[:40]))
    print('NAME SCAN', 'CLEAN' if tot == 0 else f'FOUND {tot}')
