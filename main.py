import json, os, re, sys

M = {
 'happy': 'yay wonderful delighted celebrate glad sunshine'.split(),
 'sad': 'sorry hug comfort gentle tissues heart'.split(),
 'tired': 'rest nap cozy recharge cheer pillow'.split(),
 'anxious': 'breathe steady safe calm slowly grounded'.split(),
 'angry': 'vent unfair fuming rant frustrating steam'.split(),
 'excited': 'thrilling buzzing woohoo eager ecstatic hype'.split(),
 'lonely': 'company together friend beside alone visit'.split(),
 'bored': 'game puzzle adventure explore riddle quest'.split(),
}
W = re.compile(r'\w+', re.U)

def words(s):
    return W.findall(s)

def names(s):
    return [w for w in words(s) if w[0].isupper() and w != 'I']

def solve(d):
    name, mood, hist, msg = d['name'], d['mood'], d['history'], d['message']
    mw = set(w.lower() for w in words(msg))
    rec = []
    for h in hist:
        if h.startswith('user: '):
            t = h[6:]
            if any(len(w) >= 3 and w.lower() in mw for w in words(t)):
                for n in names(t):
                    if n not in rec:
                        rec.append(n)
    last = ''
    for h in reversed(hist):
        if h.startswith('companion: '):
            last = h[11:]
            break
    lw = [w.lower() for w in words(last)]
    rem = []
    for n in names(msg):
        if 'mentioned ' + n not in rem:
            rem.append('mentioned ' + n)
    ml = M[mood]
    r = ''
    for i in range(len(ml)):
        for tail in ('', ' truly'):
            if rec:
                j = rec[0] if len(rec) == 1 else ', '.join(rec[:-1]) + ' and ' + rec[-1]
                r = 'Oh %s, %s! I\'m here, I remember %s.%s' % (name, ml[i], j, tail)
            else:
                r = 'Oh %s, %s! I\'m here, all ears.%s' % (name, ml[i], tail)
            if [w.lower() for w in words(r)] != lw:
                return {'reply': r, 'remember': rem}
    return {'reply': r, 'remember': rem}

def run(inp, outp):
    with open(inp, encoding='utf-8') as f:
        d = json.load(f)
    o = solve(d)
    os.makedirs(os.path.dirname(outp) or '.', exist_ok=True)
    with open(outp, 'w', encoding='utf-8') as f:
        f.write(json.dumps(o, ensure_ascii=False) + '\n')

def main():
    a = sys.argv[1:]
    if len(a) >= 2:
        run(a[0], a[1])
    elif os.path.isdir('/input'):
        for fn in sorted(os.listdir('/input')):
            if fn.endswith('.in'):
                run('/input/' + fn, '/output/' + fn[:-3] + '.out')
    else:
        d = json.load(sys.stdin)
        sys.stdout.write(json.dumps(solve(d), ensure_ascii=False) + '\n')

if __name__ == '__main__':
    main()
