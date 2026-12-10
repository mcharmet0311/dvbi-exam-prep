# Guide 2 · SSH into the droplet

One key per computer. Run the commands in a Positron terminal on **your own computer**, unless it says "on the droplet".

## §1 Create a key pair

| Windows | Mac |
|---|---|
| `ssh-keygen -t ed25519 -C "pc" -f "$HOME/.ssh/id_ed25519_dvbi"` | `ssh-keygen -t ed25519 -C "mac" -f ~/.ssh/id_ed25519_dvbi` |

Press Enter twice (no passphrase). This creates two files:

- `id_ed25519_dvbi`: the **private** key. It never leaves this computer.
- `id_ed25519_dvbi.pub`: the **public** key. One line starting with `ssh-ed25519`, safe to share.

## §2 Put the public key on the droplet

Copy the public key line:

| Windows | Mac |
|---|---|
| `Get-Content $HOME\.ssh\id_ed25519_dvbi.pub \| Set-Clipboard` | `pbcopy < ~/.ssh/id_ed25519_dvbi.pub` |

Then open a droplet terminal. Either use another computer that already gets in (`ssh dvbi`), or use cloud.digitalocean.com → droplet → **Console**. Run this **on the droplet**, pasting the line between the quotes:

```
echo 'ssh-ed25519 AAAA…' >> ~/.ssh/authorized_keys
cat ~/.ssh/authorized_keys
```

The `cat` must show your line (ending in `pc` or `mac`).

## §3 The config file (the alias dvbi)

File: `C:\Users\<you>\.ssh\config` (Windows) or `~/.ssh/config` (Mac). It has **no extension**. Open it in Positron: File → Open File. Each setting on **its own line**:

```
Host dvbi
    HostName 104.248.112.183
    User root
    IdentityFile ~/.ssh/id_ed25519_dvbi
    IdentitiesOnly yes
```

Test: `ssh dvbi` logs in without a password. The first time, answer `yes`. Then `exit`.

## §4 Connect Positron

1. Ctrl+Shift+P (Mac: Cmd+Shift+P) → **Remote-SSH: Connect to Host** → `dvbi`.
2. The first time, it installs a server on the droplet (1–2 min).
3. Open Folder → `/root` → "Yes, I trust the authors".
4. Terminal → New Terminal: the prompt shows `root@main-ubuntu`.

The command isn't there? Extensions (Ctrl/Cmd+Shift+X) → "Remote - SSH" → Install.

## §5 Problems

| Error | Fix |
|---|---|
| `Could not resolve hostname dvbi` | The config is missing, called `config.txt`, or has a typo (§3) |
| Everything on one line in the config | Each setting needs its own line (§3). Positron refuses to connect otherwise |
| `Permission denied (publickey)` | The droplet doesn't know this computer's key: redo §2. Details: `ssh -v dvbi` |
| `Connection timed out` | The droplet is off (DigitalOcean → power on), the IP has changed, or the Wi-Fi blocks port 22 (use your hotspot) |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | Only expected if the droplet was rebuilt: `ssh-keygen -R 104.248.112.183`, then `ssh dvbi` |
| Mac: `bad permissions` / key ignored | `chmod 700 ~/.ssh` and `chmod 600 ~/.ssh/id_ed25519_dvbi ~/.ssh/config` |
| Positron hangs on "Setting up SSH host" | First test `ssh dvbi` in a terminal. If that works: on the droplet, `ls -a ~`, delete the `.positron-server` folder, and connect again |
| SSH dead, exam running | Work in the DigitalOcean web **Console**: everything can be done there with `nano` |
