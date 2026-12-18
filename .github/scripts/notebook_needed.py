"""Decides whether the CI notebook job has to execute the notebook (Restart & Run All).

The notebook takes about 30 minutes in CI, but its result only depends on the code cells, the
dependencies, the dataset, the cache of section 10 and the CI itself. Markdown and saved outputs do not change it. So the job
compares those inputs with the ones of the last commit whose 'notebook' check passed, and only
executes the notebook when something changed:

- pull_request: the newest earlier commit of the PR with a successful 'notebook' check (a commit
  that only rewrites conclusions is not executed again). The commit tested is the merge of the PR
  with master, so new code on master also makes the notebook run.
- push to master: the head of the PR merged by this push, if its 'notebook' check passed. The
  branch has to be up to date with master before merging, so the merged code is the code that was
  tested and the notebook does not run twice. A direct push is compared with the previous commit.
- workflow_dispatch, or no earlier successful commit, or any error here: the notebook runs.

Writes run=true or run=false to $GITHUB_OUTPUT (prints it when run outside GitHub Actions).
Usage (in CI): python3 .github/scripts/notebook_needed.py
"""
import hashlib
import json
import os
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')  # the Windows console is not UTF-8 by default

NOTEBOOK = 'notebooks/aprau_grupo18.ipynb'
# Files that can change the result of the notebook run, besides its code cells
WATCHED_FILES = ['requirements.txt', '.github/workflows/ci.yml', '.github/scripts/notebook_needed.py']
# The dataset comes from the zip in Entrega1; notebooks/cache has the evaluations of section 10 (Q-learning)
WATCHED_DIRS = ['Entrega1', 'notebooks/cache']
CHECK_NAME = 'notebook'


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8',
                          check=True).stdout


def gh_api(path, pages=False):
    # GitHub REST API through the gh CLI (GH_TOKEN in CI). pages=True joins every page of a list.
    extra = ['--paginate', '--slurp'] if pages else []
    out = json.loads(subprocess.run(['gh', 'api', *extra, path], capture_output=True, text=True,
                                    encoding='utf-8', check=True).stdout)
    return [item for page in out for item in page] if pages else out


def ensure_commit(sha):
    # The checkout only has the commit being tested; fetch the other one when needed
    if subprocess.run(['git', 'cat-file', '-e', f'{sha}^{{commit}}'], capture_output=True).returncode:
        git('fetch', '--quiet', '--no-tags', '--depth=1', 'origin', sha)


def inputs(sha):
    # Fingerprint of everything that can change the notebook run: {name: hash}
    ensure_commit(sha)
    fp = {}
    try:
        nb = json.loads(git('show', f'{sha}:{NOTEBOOK}'))
        code = [''.join(c['source']) for c in nb['cells'] if c['cell_type'] == 'code']
        fp['código do notebook'] = hashlib.sha256(json.dumps(code).encode()).hexdigest()
    except subprocess.CalledProcessError:
        fp['código do notebook'] = None
    tree = git('ls-tree', '-r', sha, '--', *WATCHED_FILES, *WATCHED_DIRS)
    for line in tree.splitlines():   # "<mode> blob <hash>\t<path>"
        meta, path = line.split('\t', 1)
        fp[path] = meta.split()[2]
    return fp


def passed(sha, repo):
    runs = gh_api(f'repos/{repo}/commits/{sha}/check-runs?check_name={CHECK_NAME}&per_page=100')
    return any(r['conclusion'] == 'success' for r in runs['check_runs'])


def candidates(event_name, event, repo, sha):
    # Earlier commits whose successful 'notebook' check also covers this commit, newest first
    if event_name == 'pull_request':
        head = event['pull_request']['head']['sha']
        commits = [c['sha'] for c in
                   gh_api(f"repos/{repo}/pulls/{event['pull_request']['number']}/commits?per_page=100", pages=True)]
        return [c for c in reversed(commits) if c != head]
    if event_name == 'push':
        merged = [p['head']['sha'] for p in gh_api(f'repos/{repo}/commits/{sha}/pulls?per_page=100', pages=True)
                  if p.get('merged_at') and p.get('merge_commit_sha') == sha]
        before = event.get('before', '')
        return merged + ([before] if before.strip('0') else [])
    return []


def decide():
    event_name = os.environ.get('GITHUB_EVENT_NAME', '')
    if event_name not in ('pull_request', 'push'):
        return True, f'evento {event_name or "desconhecido"}: o notebook corre sempre'
    event = json.load(open(os.environ['GITHUB_EVENT_PATH'], encoding='utf-8'))
    repo, sha = os.environ['GITHUB_REPOSITORY'], os.environ['GITHUB_SHA']
    for ref in candidates(event_name, event, repo, sha):
        if not passed(ref, repo):
            continue
        before, now = inputs(ref), inputs(sha)
        changed = sorted(k for k in before.keys() | now.keys() if before.get(k) != now.get(k))
        if changed:
            return True, f'mudou em relação a {ref[:7]} (último commit com o notebook a passar): {", ".join(changed)}'
        return False, (f'o código do notebook, as dependências, o dataset e o CI são iguais aos de {ref[:7]}, '
                       f'em que o notebook já passou')
    return True, 'não há nenhum commit anterior com o notebook a passar'


try:
    run, reason = decide()
except Exception as exc:   # never skip the notebook because of an error here
    run, reason = True, f'erro ao comparar ({type(exc).__name__}: {exc}); o notebook corre'

print(f"{'Executar' if run else 'Não é preciso executar'} o notebook: {reason}")
out = os.environ.get('GITHUB_OUTPUT')
if out:
    with open(out, 'a', encoding='utf-8') as f:
        f.write(f"run={'true' if run else 'false'}\n")
summary = os.environ.get('GITHUB_STEP_SUMMARY')
if summary:
    with open(summary, 'a', encoding='utf-8') as f:
        f.write(f"**Notebook {'executado' if run else 'não executado'}:** {reason}\n")
