#!/usr/bin/env python3
"""python3 freeze.py make | check | thaw   Every file a picture depends on, with its checksum, in freeze.json.
   While freeze.json exists, render.py refuses to start or to go on to the next scene if one of these files was changed (it names them). thaw = delete the list."""
from lib import *
J=S+'freeze.json'
def files():
    F={os.path.normpath(os.path.join(S,x)) for m in glob.glob(S+'dist/s[01][0-9].meta.json') for x in json.load(open(m))['inputs'] if x!='entry.js' and 'node_modules' not in x}
    F|={f for p in('sets/out/*','sets/tex/*','chars/out/*.glb') for f in glob.glob(R+p) if os.path.isfile(f)}|{S+x for x in('facelight.json','fell.ttf','lib.py','render.py','join.py','freeze.py')}|{R+'audio/timeline.json'}
    return sorted(F)
def md(f):return hashlib.md5(open(f,'rb').read()).hexdigest()
def changed():
    if not os.path.exists(J):return []
    return [f for f,h in json.load(open(J)).items() if not os.path.exists(R+f) or md(R+f)!=h]
if __name__=='__main__':
    a=(sys.argv[1:]+['check'])[0]
    if a=='make':
        for s in scenes():
            if s<'s90':build(s)
        json.dump({f[len(R):]:md(f) for f in files()},open(J,'w'),indent=0);print(len(files()),'files frozen')
    elif a=='thaw':os.path.exists(J) and os.remove(J)
    else:c=changed();print('changed: '+' '.join(c) if c else 'all frozen files untouched' if os.path.exists(J) else 'not frozen')
