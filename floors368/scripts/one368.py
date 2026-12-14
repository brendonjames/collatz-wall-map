"""Build 368: run one weight leaf (k, E[, c]) and print its record.  NFREE env sets the weight (19 = weight 20, 17 = weight 18)."""
import sys, time, json, resource
sys.path.insert(0, '/mnt/project-files/floors368/scripts')
import wengine368 as W
k = int(sys.argv[1]); E = [int(x) for x in sys.argv[2].split(',') if x]; c = int(sys.argv[3]) if len(sys.argv) > 3 else 1
t = time.time(); st = W.Leaf(k, E, c=c).run()
st['t'] = round(time.time() - t, 1); st['maxrss_MB'] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024
st['kills'] = {str(a): b for a, b in st['kills'].items()}; print(json.dumps(st)[:600])
