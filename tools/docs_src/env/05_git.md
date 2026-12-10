# Guide 5 · Git and GitHub (from the droplet)

Git runs **on the droplet**, which has its own SSH key for GitHub. So it works the same from the PC and from the Mac.

## §1 How it's set up

- Key: `/root/.ssh/id_ed25519_github` (+ `.pub` on GitHub → Settings → SSH and GPG keys)
- `/root/.ssh/config` on the droplet contains:

```
Host github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_github
```

## §2 Test

```
ssh -T git@github.com        # "Hi <username>! You've successfully authenticated"
git config --global user.name
```

## §3 Clone with SSH, not HTTPS

```
cd /root
git clone git@github.com:<user>/<repo>.git
```

The SSH address is on GitHub → Code → SSH.

## §4 Problems

| Error | Fix |
|---|---|
| `Permission denied (publickey)` | Test with `ssh -T git@github.com`; check `/root/.ssh/config` (§1) and that the key is on GitHub |
| `Please tell me who you are` | `git config --global user.name "Name"` and `git config --global user.email "you@example.com"` |
| `! [rejected] … (fetch first)` | `git pull`, resolve any conflicts, `git add`, `git commit`, `git push` |
| Conflict markers `<<<<<<<` `=======` `>>>>>>>` | Keep the right version, delete **all three** marker lines, then `git add <file>` and `git commit` |
| The push asks for a password | Cloned via HTTPS: `git remote set-url origin git@github.com:<user>/<repo>.git` |
| `github.com: Host key verification failed` | Run `ssh -T git@github.com` once and answer `yes` |
