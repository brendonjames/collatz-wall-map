"""Build 325 P0.1: shadow census, n <= 600, base-3 digit sum S3(2^n) <= 18.
A relaxed weight-w anchor: 2^n = 1 + (w - 1) powers 3^e, e >= 1, repeats allowed.  That needs n even (2^n = 1 mod 3) and
S3(2^n - 1) = S3(2^n) - 1 <= w - 1 with the same parity (a split 3^a -> 3 * 3^(a-1) adds 2 terms).  So weight-16 anchors are
exactly the even n with S3(2^n) <= 16 (S3 is always even... checked below)."""
import sys, json
def tr(x):
    t = []
    while x: t.append(x % 3); x //= 3
    return t
rows = []
out = []
def say(s): print(s); out.append(s)
say('n | S3 | trits (low first) | positions of 2s | lowest 2 | weight-16 anchor?')
odd = 0
for n in range(0, 601):
    t = tr(2 ** n); s = sum(t)
    if s % 2: odd += 1
    if s <= 18:
        twos = [i for i, d in enumerate(t) if d == 2]
        anc16 = (n % 2 == 0 and s <= 16 and (2 ** n - 1) // 3 >= 15)   # enough room to split up to 15 terms
        rows.append(dict(n=n, S3=s, trits=''.join(map(str, t)), twos=twos, low2=(twos[0] if twos else None), anchor16=anc16))
        say(f'{n} | {s} | {"".join(map(str, t))} | {twos} | {twos[0] if twos else "-"} | {"yes" if anc16 else ""}')
say(f'n with odd S3 among 0..600: {odd} (S3(2^n) = 2^n mod 2 ... digit sum = value mod 2, so S3 is odd only for n = 0)')
big = [r['n'] for r in rows if r['n'] > 40]
say(f'largest n with S3 <= 18: {max(r["n"] for r in rows)}; any n > 40: {big}')
new16 = [r for r in rows if r['S3'] == 16]
say(f'S3 = 16 exactly: {[r["n"] for r in new16]};  S3 = 18: {[r["n"] for r in rows if r["S3"] == 18]}')
a = [r for r in rows if r['anchor16'] and r['low2'] is not None]
say(f'weight-16 anchors that contain a 2: {len(a)}; deepest lowest-2 trit = {max(r["low2"] for r in a)} (n = {max(a, key=lambda r: r["low2"])["n"]}); deepest highest-2 trit = {max(r["twos"][-1] for r in a)}')
say(f'anchors with no 2 at all (pure {{0,1}} 2^n): {[r["n"] for r in rows if r["anchor16"] and r["low2"] is None]}')
json.dump(rows, open(sys.argv[1] + '.json', 'w'), indent=1)
open(sys.argv[1] + '.txt', 'w').write('\n'.join(out) + '\n')
