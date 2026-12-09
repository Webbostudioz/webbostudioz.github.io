"""Business system slimmed to one 'Order lands' card; Promises ("why") section removed; security ("safe") stays.
Run after blackhole.py, before build.py. Idempotent (skips when #bzHost is already there)."""
import re, os, shutil
P = '/home/claude/webbo-canvas/project/'
HERE = os.path.dirname(os.path.abspath(__file__))
island = open(os.path.join(HERE, 'bz_island.js'), encoding='utf-8').read().rstrip() + '\n'
island = '\n'.join(('    ' + l if l.strip() else l) for l in island.split('\n'))

METHODS = '''  bzSync(bn) {
    this._bzBn = bn;
    if (this._bzq) return;
    this._bzq = requestAnimationFrame(() => {
      this._bzq = 0;
      const host = document.getElementById('bzHost');
      if (!host) return;
      if (host.__bz) { if (host.__bz.bn !== this._bzBn) host.__bz.setLang(this._bzBn); return; }
      try { host.__bz = this.bzMount(host, this._bzBn); } catch (e) { try { console.error(e); } catch (e2) {} }
    });
  }
  bzMount(host, bn0) {
''' + island + '''  }
'''

def cut_section(s, sid):
    a = s.index('<section id="%s"' % sid)
    b = s.index('</section>', a) + len('</section>')
    # also eat the blank line after
    while s[b:b+1] == '\n': b += 1
    return s[:a], s[a:b], s[b:]

for fn, sec in (('Main.dc.html', '<section id="biz" style="position: relative; max-width: 1440px; margin: 0 auto; padding: 150px 56px 150px; box-sizing: border-box">\n    <div id="bzHost"></div>\n  </section>\n\n  '),
                ('HomePhone.dc.html', '<section id="biz" style="position: relative; padding: 80px 18px 40px">\n    <div id="bzHost"></div>\n  </section>\n\n  ')):
    s = open(P + fn, encoding='utf-8').read()
    if 'id="bzHost"' in s:
        print(fn, 'already slim'); continue
    shutil.copy(P + fn, P + fn + '.pre-bz')
    pre, old, post = cut_section(s, 'biz')
    s = pre + sec + post
    for sid in ('why',):
        pre, old, post = cut_section(s, sid)
        s = pre + post
    n0 = s.count('  renderVals() {\n')
    assert n0 == 1, n0
    s = s.replace('  renderVals() {\n', METHODS + '  renderVals() {\n', 1)
    k = "    const st = this.state, bn = st.lang === 'bn';\n"
    assert s.count(k) == 1
    s = s.replace(k, k + '    this.bzSync(bn);\n', 1)
    # stop the old demo's timers
    s, c1 = re.subn(r"    this\.startTour\(\);\n", "", s, count=1)
    s, c2 = re.subn(r"    this\.t5 = setInterval\(\(\) => \{ if \(this\.state\.wAuto\).*\n", "", s, count=1)
    s, c3 = re.subn(r"    this\.t3 = setInterval\(\(\) => \{ if \(this\.simN < 30\).*\n", "", s, count=1)
    print(fn, 'timers removed', c1, c2, c3, 'size', len(s))
    open(P + fn, 'w', encoding='utf-8').write(s)
