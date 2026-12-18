/* Build 443 E1: exact affine carry-state census U_p(t), disk-streamed, no sorting.
   States (k, c) with c < p^k. Every state has exactly ONE even child and ONE odd child:
     x = c + [c odd] p^k   -> even child (k, x/2)          values: evens c/2 in [0, p^k/2), then odds (c + p^k)/2 in [p^k/2, p^k)
     x = c + [c even] p^k  -> odd child (k+1, (p x + 1)/2)  values: odds (pc+1)/2 first, then evens (p(c + p^k)+1)/2  (both ascending)
   So level t+1, slot k, is the merge of two ascending streams (E from slot k, O from slot k-1); a duplicate is exactly a
   merge point (pb + 1, b). Files hold ascending values, 8 bytes while p^k < 2^64, 16 bytes beyond.
   usage: merge443 p T DIR [TSTART]  (TSTART > 0 resumes from DIR level files)  -> prints "t U collisions" lines and per-k at the end */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int P; static u128 PK[80]; static const char *DIR;
static int W(int k){ return PK[k] <= (u128)UINT64_MAX ? 8 : 16; }
typedef struct { FILE *f; int w; char *buf; size_t n, i; int eof; } Rd;
#define BUFN (1<<20)
static void rd_open(Rd *r, int t, int k){ char fn[512]; sprintf(fn, "%s/L%d_k%d.bin", DIR, t, k); r->f = fopen(fn, "rb"); r->w = W(k); r->buf = malloc((size_t)BUFN * 16); r->n = r->i = 0; r->eof = (r->f == NULL); }
static int rd_next(Rd *r, u128 *v){
  if (r->eof) return 0;
  if (r->i == r->n){ r->n = fread(r->buf, r->w, BUFN, r->f); r->i = 0; if (r->n == 0){ r->eof = 1; return 0; } }
  if (r->w == 8){ uint64_t x; memcpy(&x, r->buf + r->i * 8, 8); *v = x; } else memcpy(v, r->buf + r->i * 16, 16);
  r->i++; return 1;
}
static void rd_close(Rd *r){ if (r->f) fclose(r->f); free(r->buf); }
/* filtered child streams */
typedef struct { Rd a, b; int phase; int k; int odd; } Stream;   /* odd = 0: E stream of slot k; odd = 1: O stream from slot k (goes to k+1) */
static void st_open(Stream *s, int t, int k, int odd){ rd_open(&s->a, t, k); rd_open(&s->b, t, k); s->phase = 0; s->k = k; s->odd = odd; }
static int st_next(Stream *s, u128 *out){
  u128 c;
  for (;;){
    if (s->phase == 0){
      if (!rd_next(&s->a, &c)){ s->phase = 1; continue; }
      if (!s->odd){ if ((c & 1) == 0){ *out = c >> 1; return 1; } }
      else { if (c & 1){ *out = ((u128)P * c + 1) >> 1; return 1; } }
    } else {
      if (!rd_next(&s->b, &c)) return 0;
      if (!s->odd){ if (c & 1){ *out = (c + PK[s->k]) >> 1; return 1; } }
      else { if ((c & 1) == 0){ *out = ((u128)P * (c + PK[s->k]) + 1) >> 1; return 1; } }
    }
  }
}
static void st_close(Stream *s){ rd_close(&s->a); rd_close(&s->b); }
typedef struct { FILE *f; int w; char *buf; size_t n; } Wr;
static void wr_open(Wr *w, int t, int k){ char fn[512]; sprintf(fn, "%s/L%d_k%d.bin", DIR, t, k); w->f = fopen(fn, "wb"); w->w = W(k); w->buf = malloc((size_t)BUFN * 16); w->n = 0; }
static void wr_put(Wr *w, u128 v){ if (w->w == 8){ uint64_t x = (uint64_t)v; memcpy(w->buf + w->n * 8, &x, 8); } else memcpy(w->buf + w->n * 16, &v, 16); if (++w->n == BUFN){ fwrite(w->buf, w->w, w->n, w->f); w->n = 0; } }
static void wr_close(Wr *w){ if (w->n) fwrite(w->buf, w->w, w->n, w->f); fclose(w->f); free(w->buf); }
static void rm_level(int t, int kmax){ char fn[512]; for (int k = 0; k <= kmax; k++){ sprintf(fn, "%s/L%d_k%d.bin", DIR, t, k); remove(fn); } }
int main(int argc, char **argv){
  P = atoi(argv[1]); int T = atoi(argv[2]); DIR = argv[3]; int T0 = argc > 4 ? atoi(argv[4]) : 0;
  PK[0] = 1; for (int i = 1; i < 80; i++) PK[i] = PK[i - 1] * (u128)P;
  if (T0 == 0){ Wr w; wr_open(&w, 0, 0); wr_put(&w, 0); wr_close(&w); }
  static long long cnt[80];
  for (int t = T0; t < T; t++){
    int kmax = t;                     /* level t has k <= t */
    long long U = 0, coll = 0;
    for (int k = 0; k <= t + 1; k++){
      Stream E, O; int hasE = k <= kmax, hasO = k >= 1;
      if (hasE) st_open(&E, t, k, 0);
      if (hasO) st_open(&O, t, k - 1, 1);
      Wr w; wr_open(&w, t + 1, k);
      u128 e, o; int ge = hasE ? st_next(&E, &e) : 0, go = hasO ? st_next(&O, &o) : 0; long long n = 0;
      while (ge || go){
        if (ge && go && e == o){ wr_put(&w, e); n++; coll++; ge = st_next(&E, &e); go = st_next(&O, &o); }
        else if (ge && (!go || e < o)){ wr_put(&w, e); n++; ge = st_next(&E, &e); }
        else { wr_put(&w, o); n++; go = st_next(&O, &o); }
      }
      wr_close(&w); if (hasE) st_close(&E); if (hasO) st_close(&O);
      cnt[k] = n; U += n;
      if (k >= 1){ char fn[512]; sprintf(fn, "%s/L%d_k%d.bin", DIR, t, k - 1); remove(fn); }   /* source k-1 is no longer needed */
    }
    rm_level(t, kmax);
    printf("t %d U %lld collisions %lld frac %.6f\n", t + 1, U, coll, (double)U / (double)((u128)1 << (t + 1)));
    fflush(stdout);
    if (t + 1 == T){ printf("perk"); for (int k = 0; k <= T; k++) printf(" %d:%lld", k, cnt[k]); printf("\n"); }
  }
  return 0;
}
