"""Rebuild the five core books (gan chuna sim soa shin) from the subject pages and kmed-private notes in one go.

    python -X utf8 tools/core_rebuild.py gan sim          # only these books
    python -X utf8 tools/core_rebuild.py all              # all five
    python -X utf8 tools/core_rebuild.py all --keep DIR   # also keep the readable dumps (<book>_plain.html) in DIR

Reads the password from ../kmed-private/말야마_비밀번호.txt and passes it to the builders through KMED_PV_PW;
it is never printed. Dumps go to a temp folder outside the repo. Writes pv/core_<book>.json|bin, pv/sum_sim.bin
(button) and the button on the subject page, exactly as the manual commands in kmed-private/README_인수인계.md.
"""
import os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIV = os.path.join(os.path.dirname(ROOT), 'kmed-private')
PAGE = {'gan': '간계내과학', 'chuna': '추나의학', 'sim': '심계내과학', 'soa': '소아과', 'shin': '신계내과학'}
# book -> [(notes json, section regex, budget)]; one entry per dump, in the order core_build.py takes them
PARTS = {
    'gan': [('core_notes_gan1.json', 'sec-ch[1-7]', 16000), ('core_notes_gan2.json', 'sec-m[1-7]', 16000)],
    'chuna': [('core_notes_chuna.json', None, 21000)],
    'sim': [('core_notes_sim1.json', 'sec-ch[1-5]$', 16000), ('core_notes_sim2.json', 'sec-ch([6-9]|1[01])$', 16000)],
    'soa': [('core_notes_soa1.json', 'sec-ch[1-5]$', 16000), ('core_notes_soa2.json', 'sec-ch([6-9]|10)$', 16000)],
    'shin': [('core_notes_shin.json', 'sec-s[1-5]$', 21000)],
}
TXT = ['sim1', 'sim2', 'soa1', 'soa2', 'shin']  # notes kept as .txt, turned into .json by core_notes_txt.py


def run(cmd, cwd=ROOT, env=None):
    r = subprocess.run([sys.executable, '-X', 'utf8', *cmd], cwd=cwd, env=env)
    if r.returncode:
        sys.exit(f'stopped: {" ".join(cmd[:2])} failed')


def main():
    args = sys.argv[1:]
    keep = None
    if '--keep' in args:
        i = args.index('--keep'); keep = os.path.abspath(args[i + 1]); del args[i:i + 2]
        os.makedirs(keep, exist_ok=True)
    books = list(PARTS) if args in ([], ['all']) else args
    bad = [b for b in books if b not in PARTS]
    if bad:
        sys.exit(f'unknown book {bad}; use {" ".join(PARTS)} or all')
    pw = open(os.path.join(PRIV, '말야마_비밀번호.txt'), encoding='utf-8').read().strip()
    env = {**os.environ, 'KMED_PV_PW': pw}
    tx = [t for t in TXT if any(t.startswith(b) for b in books)]
    if tx:
        run(['core_notes_txt.py', *tx], cwd=PRIV)
    tmp = tempfile.mkdtemp(prefix='kmed_core_')
    for b in books:
        dumps = []
        for n, (notes, secs, budget) in enumerate(PARTS[b], 1):
            d = os.path.join(tmp, f'{b}{n}.html')
            cmd = ['tools/sum_build.py', f'{PAGE[b]}_기말핵심_기출마스터북.html', b, '--core', os.path.join(PRIV, notes),
                   '--budget', str(budget), '--dump', d]
            run(cmd + (['--secs', secs] if secs else []), env=env)
            dumps.append(d)
        plain = os.path.join(keep or tmp, f'{b}_plain.html')
        run(['tools/core_build.py', b, *dumps, '--plain', plain], env=env)
    print('done:', ' '.join(books), '| readable copies:', keep or tmp)


if __name__ == '__main__':
    main()
