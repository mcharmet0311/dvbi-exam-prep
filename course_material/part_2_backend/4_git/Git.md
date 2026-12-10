# Git

_Source: Git.html — 33 slides_

## 1. GIT

![Git logo](Git_img/s01_1.png)

## 2. Introduction

- What is Git?
  - A version control system recording changes to files
  - Enables recalling of previous project versions
  - A Distributed version control system: Each client fully mirrors the repository and its whole history
  - Enables multiple developers to work simultaneously on a project
  - Branching allows isolating and experimenting with new features
  - Open-source
- Why you should learn it
  - Industry standard
  - Facilitates your smooth entry into development teams or BI project
  - Allow you to contribute to BI projects
  - Better use of open-source projects made available on Github
  - Enables you to fork projects from Github

## 3. Version control with GIT

- Considers each version as a snapshot of all the files in the project

![Checkins over time: versions 1 to 5 of a project, each a snapshot of files A, B and C, where unchanged files point back to the previous version](Git_img/s03_2.png)

## 4. Stage, commit, Push, and pull

Local your computer or droplet

Remote e.g. GitHub

Working
directory

the files you work on

Stage

`git add`
one or multiple files

Staging
area

changes ready for the next commit

Commit

`git commit`

Local
repository

your commits: the project history

Push

`git push`

Remote
repository

the copy you share with others

Pull

`git pull`

## 5. Branching with git

![Diagram of the two branches. The feature branch diverges from the main branch, goes through stages for Commit changes, Submit pull request and Discuss proposed changes, and is then merged back into main](Git_img/s05_3.png)

- A pull request, is a request to merge two branches

## 6. First repository and branching

## 7. Step I

- Create an account on Github
- Create a new public repository and switch ”Add README” to ”On”
- Create a new branch: click the ”main” dropdown, type ”readme-edits” and click ”Create branch readme-edits from main”

![Configuration section of the Create a new repository page: Choose visibility Public, Add README switched On, Add .gitignore, Add license and the Create repository button](Git_img/s07_4.png)

![Branch dropdown on the repository page with readme-edits typed in the Find or create a branch field and the item Create branch readme-edits from main](Git_img/s07_5.png)

## 8. Step II

- In the ”readme-edits” branch, open README.md, click the pencil icon and edit the file, for example like this

![GitHub editor for README.md in the readme-edits branch, with the Edit and Preview tabs and the Commit changes button](Git_img/s08_6.png)

Try changing between ”edit” and ”preview”

- Click ”Commit changes…”, write a small extended description of your commit (E.g., ”My first commit to a branch”), keep ”Commit directly to the readme-edits branch” and click ”Commit changes”

![Commit changes dialog with the commit message Update README.md, the extended description My first commit to a branch, Commit directly to the readme-edits branch selected and the Commit changes button](Git_img/s08_7.png)

## 9. Pull request

- You are requesting someone to merge one branch into another branch
- Shows how the content of the two branches differs
- The code can be discussed before it is merged into the other branch
- It is not the same as a ”Pull”, which refers to pulling changes into your local repository from a remote repository on the *same* branch

![Diagram of the two branches. The feature branch diverges from the main branch, goes through stages for Commit changes, Submit pull request and Discuss proposed changes, and is then merged back into main](Git_img/s09_8.png)

## 10. Step III

![Repository page in the readme-edits branch: a yellow banner says readme-edits had recent pushes with the Compare & pull request button; the branch is 1 commit ahead of main and the Contribute menu is open with the Compare and Open pull request buttons](Git_img/s10_9.png)

![Comparing changes page for base main and compare readme-edits, Able to merge, with the Create pull request button and the diff of README.md](Git_img/s10_10.png)

Compare the changes made to the README.md file: in the ”readme-edits” branch, click ”Contribute” and then ”Compare”

Then click ”Create pull request” to open a pull request that merges your committed changes in ”readme-edits” into ”main”

*Shortcut: right after a commit, the yellow banner’s ”Compare & pull request” opens the pull request form of Step IV directly*

## 11. Step IV

- Add a title and a description to the pull request
- The description should explain what will be updated if the branch is merged with the main branch
- Note that one pull request (a request to merge branches) can contain several individual commits

![Pull request form with Add a title (Update README.md), Add a description (Added content about my aspiration to learn more about Git.) and the Create pull request button](Git_img/s11_11.png)

Title

Description

![base: main, compare: readme-edits, Able to merge](Git_img/s11_12.png)

We can merge the readme-edits

Branch into the main branch

## 12. Step V

![Merge box of the pull request: No conflicts with base branch, Merging can be performed automatically, with the Merge pull request button](Git_img/s12_13.png)

- As there are no conflicts with the main branch, we can merge the branches
  - In case of conflicts (we will see examples later), these need to be resolved before merging

Merge branches

![This commit will be authored by the noreply address of the account, with the Confirm merge and Cancel buttons](Git_img/s12_14.png)

Confirming the merge

## 13. Step VI

- As we are done with the readme-edits branch, we can delete it
  - Right after the merge: click ”Delete branch” on the pull request page

![Merged pull request: Pull request successfully merged and closed, You're all set, the readme-edits branch can be safely deleted, with the Delete branch button](Git_img/s13_15.png)

- Or later: in the branch dropdown, click ”View all branches” and then the trash icon next to the branch

![Branch dropdown on the repository page with the branches main and readme-edits and the View all branches link](Git_img/s13_16.png)

![Your branches on the Branches page: readme-edits with its merged pull request #1 and the delete (trash can) icon](Git_img/s13_17.png)

## 14. Resolving Conflicts

## 15. When can merge conflicts occur?

- Merge conflicts often happen when
  - In a merge or a pull, there are different versions of the same line(s) in a code/text
  - One person edits a file while another person deletes it
- All conflicts must be resolved before two branches can be merged, or before we can pull remote changes
- Merging branches or merging updates from a pull can be done *automatically* when changes are in different lines of text or different files

## 16. Example of a conflict

![Dockerfile in branch main: FROM astral/uv:python3.14-trixie-slim, RUN apt-get update && apt-get install -y git cron](Git_img/s16_18.png)

Branch: main

![Dockerfile in branch Docker_edits1: RUN apt-get update && apt-get install -y git cron curl](Git_img/s16_19.png)

![Dockerfile in branch Docker_edits2: RUN apt-get update && apt-get install -y git cron wget](Git_img/s16_20.png)

Branch: Docker_edits1

Branch: Docker_edits2

![Comparing changes with base Docker_edits2 and compare Docker_edits1: Can't automatically merge](Git_img/s16_21.png)

*Pull request* (request to pull Docker_edits1 into Docker_edits2)

![GitHub's conflict editor: the Dockerfile with the conflict markers <<<<<<< Docker_edits1 (Current change), ======= and >>>>>>> Docker_edits2 (Incoming change) around the two RUN lines, and the links Accept current change, Accept incoming change and Accept both changes](Git_img/s16_22.png)

*Need to resolve conflict*

*<<<<<<< Docker_edits1:* Indicates the beginning of the conflict from the branch we wish to merge from =======: Separates the conflicting lines in the two branches

>>>>>>> Docker_edits2: Indicates the end of the conflict in the branch we wish to merge into

![Resolved Dockerfile: RUN apt-get update && apt-get install -y git cron curl wget](Git_img/s16_23.png)

*Manual edit of file*

![Mark as resolved button](Git_img/s16_24.png)

![Commit merge button](Git_img/s16_25.png)

![Merge pull request button](Git_img/s16_26.png)

![Dockerfile in branch Docker_edits2 after the merge: RUN apt-get update && apt-get install -y git cron curl wget](Git_img/s16_27.png)

Branch: Docker_edits2

## 17. Assignment I

1. Create a new branch
2. Edit the README.md file in both the main branch and the new branch to induce a merge conflict.
3. Merge the new branch into the main branch and resolve any conflicts
4. Delete the new branch after successful merging

## 18. Git on the droplet – with Positron

## 19. Git on the droplet

Your laptop

Positron: the window you work in

SSH

Positron connects to the droplet (Droplet and SSH setup guide)

Your droplet

git and the project folder `/root/dvbi` with the local repository

SSH key

git pushes to and pulls from GitHub (slides 21–22)

GitHub

the remote repository, e.g. `your-username/dvbi`

- Positron runs git on the droplet: the Source Control view ![The Source Control icon in the bar on the far left of Positron](Git_img/s19_28.png) in the bar on the far left is a visual interface for the git commands
- git came with Ubuntu on the droplet: `git --version``git --version` prints the version of git, e.g. git version 2.43.0 Our python container also has git (Docker II), but Positron runs git on the droplet, where the project folder is
- Once per droplet: tell git who you are, and give GitHub an SSH key (slides 20–22)
- Then for our project: make `/root/dvbi` a repository, keep the secrets out, commit and push (slides 23–27)

## 20. Setting up Git

Run these commands once, in the terminal of the Positron window that is connected to your droplet. Copy and paste one line at a time, and change the name and email to your own before you press Enter:

```bash
git config --global user.name "Your Name"
```

What the line does: `user.name`: your name, as git writes it into every commit (GitHub shows it next to your commits)

```bash
git config --global user.email "your.email@example.com"
```

What the line does: `user.email`: the email in your commits. Use the email of your GitHub account, so GitHub links the commits to you To keep your email private, use the noreply address that GitHub shows under Settings → Emails, e.g. 12345678+username@users.noreply.github.com

```bash
git config --global init.defaultBranch main
```

What the line does: New repositories start with the branch `main`, as on GitHub. Without the setting, git calls the first branch `master` Positron’s “Initialize Repository” already uses `main`: the setting is for `git init` in the terminal

```bash
git config --global pull.rebase false
```

What the line does: When you pull, and both the droplet and GitHub have new commits, git merges them with a merge commit (slide 28) Without the setting, git stops with “fatal: Need to specify how to reconcile divergent branches”

```bash
git config --list
```

What the line does: Lists your settings, e.g. user.name=Your Name

- `--global`: the settings apply to all repositories of the user root on the droplet. Git keeps them in the file `/root/.gitconfig`
- Git writes your name and email into every commit you make. Positron’s Source Control uses the same settings
- We store no password: GitHub will recognize the droplet by an SSH key (next slides)

(hover over a line of the code to see what it does)

## 21. An SSH key for GitHub (1/2)

GitHub must recognize your droplet when git pushes. As for the droplet itself (Droplet and SSH setup guide), we use a key pair: the droplet keeps the private key, and GitHub gets the public key

1. Create the key pair on the droplet, and press Enter twice (no passphrase):
```bash
ssh-keygen -t ed25519 -C "dvbi droplet" -f ~/.ssh/id_ed25519_github
```
What the command does: `ssh-keygen` creates a new key pair `-t ed25519`: the key type, short and safe (as for the droplet) `-C "dvbi droplet"`: a comment at the end of the public key, so you can tell your keys apart on GitHub `-f ~/.ssh/id_ed25519_github`: the file of the private key. The public key gets the same name with `.pub`
2. Tell SSH to use this key for GitHub: in Positron, File → New File… → Text File, paste the lines below, and save the file as `/root/.ssh/config`
```bash
Host github.com
 User git
 IdentityFile ~/.ssh/id_ed25519_github
 IdentitiesOnly yes
```
What the line does: The lines below `Host` apply when SSH connects to github.com, e.g. when git pushes
GitHub’s SSH user is always `git`: GitHub tells you apart by your key
The private key to use for github.com: the one you just created
Use only this key for github.com, not the other keys on the droplet
3. Print the public key, and copy the line that starts with `ssh-ed25519`:
```bash
cat ~/.ssh/id_ed25519_github.pub
```

![Terminal: ssh-keygen -t ed25519 -C dvbi droplet -f ~/.ssh/id_ed25519_github asks twice for a passphrase (empty for no passphrase), saves the key pair in /root/.ssh/id_ed25519_github and .pub, and shows the fingerprint and randomart. Then cat ~/.ssh/id_ed25519_github.pub prints the public key: ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAA... dvbi droplet](Git_img/s21_29.png)

*Red: the two questions where you press Enter, and the public key to copy*

## 22. An SSH key for GitHub (2/2)

1. On GitHub: profile picture (top right) → Settings → SSH and GPG keys → New SSH key

![The Access section of the GitHub settings menu with SSH and GPG keys selected](Git_img/s22_30.png)

1. Title: a name for the key, e.g. ”dvbi droplet”. Key: paste the public key. Click ”Add SSH key”GitHub may ask you to confirm that it is you before it adds the key: with the GitHub Mobile app or with your GitHub password No GitHub Mobile app? Choose your password instead: type your GitHub password and click ”Confirm”

![GitHub's Add new SSH Key form with the title dvbi droplet, the key type Authentication Key, the public key pasted into the Key field and the Add SSH key button](Git_img/s22_31.png)

1. Test the key in the terminal on the droplet: `ssh -T git@github.com`. The first time, answer `yes`SSH meets github.com for the first time and shows its fingerprint. GitHub publishes the fingerprint in its documentation (SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU) After `yes`, the droplet remembers github.com in the file `~/.ssh/known_hosts` and does not ask again: GitHub greets you with your username

![Terminal: ssh -T git@github.com asks whether to continue connecting to github.com with the ED25519 key fingerprint SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU, the answer is yes, and GitHub replies Hi dmdvben! You've successfully authenticated, but GitHub does not provide shell access.](Git_img/s22_32.png)

When you delete the dropletDelete its key on GitHub as well: Settings → SSH and GPG keys → Delete. Whoever holds the private key can push to all your repositories

## 23. Make the project folder a repository

1. Open the project folder: File → Open Folder…, type `/root/dvbi/` and click OK
  - Not `/root`: Positron makes the open folder the repository, and `/root` holds your private keys in `.ssh`
2. Click the Source Control icon ![The Source Control icon](Git_img/s23_33.png) and then ”Initialize Repository”What it does: Runs `git init`: creates the hidden folder `.git` in `/root/dvbi`. It is the local repository, where git keeps all commits Do not click ”Publish to GitHub”: it would send all files to GitHub right away, also the secrets
3. Git now sees all the files in the folder. They are listed under Changes with a U (untracked), also `postgres/.env` with the database password and Python’s `__pycache__` file
  - Do not commit yet: first `.gitignore` (next slide)

![Positron's Open Folder dialog with /root/dvbi/ typed in, the OK button, and the folders dash, postgres and python](Git_img/s23_34.png)

![The Source Control view before the repository exists, with the buttons Initialize Repository and Publish to GitHub](Git_img/s23_35.png)

![The Source Control view after Initialize Repository: six Changes marked U, compose.yaml, app.py and Dockerfile in dash, app.cpython-314.pyc in dash/__pycache__, .env in postgres, and Dockerfile in python](Git_img/s23_36.png)

## 24. Add to .gitignore

- Right after creating the repository, create the file `.gitignore` in `/root/dvbi` (in the Explorer: right-click below the files → New File…), and paste:
```bash
# Secrets, such as passwords, stay on the droplet
.env

# Files that Python creates when it runs the code
__pycache__/
```
- A line can be a name (`.env`, in every folder), a folder (`__pycache__/`), or a pattern (`*.log`: all names that end with .log)
- Ignored files leave the Changes and turn grey in the Explorer. Or: right-click a file under Changes → ”Add to .gitignore”
- Already committed a secret?Add the file to `.gitignore`, run `git rm --cached [name_of_file]`, and commit: git stops tracking the file The older commits still contain it, also on GitHub A password that has reached GitHub must be changed
- Assignment: create the file `scratch.py` for your own experiments, add it to `.gitignore`, and check that Source Control only lists the changed `.gitignore`

![Positron's Explorer with .gitignore open: the ignored __pycache__ folder, app.cpython-314.pyc and .env are shown in grey, while app.py, the Dockerfiles, .gitignore and compose.yaml are marked U](Git_img/s24_37.png)

![The Source Control view after adding .gitignore: five Changes, .gitignore, compose.yaml, app.py, Dockerfile in dash and Dockerfile in python. The .env and the .pyc file are gone](Git_img/s24_38.png)

*Explorer: .env and __pycache__ are grey (ignored)*

*Source Control: five files left, without the secrets*

## 25. Push local repository to GitHub I

- Our files are not in the repository yet. As on slide 4, we first stage them, and then commit them

1. Hover over ”Changes” and click + (Stage All ChangesLike `git add` for all files: they move to ”Staged Changes”, marked A (added))
2. Write a message that says what the commit does, e.g. ”First commit of the dvbi project”
3. Click ✓ CommitLike `git commit -m "First commit of the dvbi project"` With nothing staged, Positron asks whether to stage all changes and commit them directly

- The commit is now in the local repository on the droplet. Next, we push it to GitHub

![Source Control with the mouse over Changes: the + button Stage All Changes appears next to the five changed files](Git_img/s25_39.png)

![Source Control with the message First commit of the dvbi project, the Commit button, and five Staged Changes marked A](Git_img/s25_40.png)

*1. Stage All Changes*

*2. Message and 3. Commit*

## 26. Push local repository to GitHub II

1. On GitHub: click + (top right) → New repository
2. Repository name: `dvbi`. Choose visibility: PrivateOnly you and the collaborators you invite can see the repository Our project holds no secrets (the `.env` stays on the droplet), but private is a safe default. Keep ”Add README” Off: the repository must be empty, as all our files come from the droplet. Click ”Create repository”
3. GitHub shows ”Quick setup”: click SSHAn SSH address uses your SSH key, so git can push without a password An HTTPS address would ask for a password or a token when you push and copy the address, e.g. `git@github.com:your-username/dvbi.git`

![GitHub's Quick setup for the new repository with SSH selected and the address git@github.com:dmdvben/dvbi.git](Git_img/s26_41.png)

![Create a new repository, General: owner dmdvben and repository name dvbi, dvbi is available](Git_img/s26_42.png)

![Create a new repository, Configuration: visibility Private, Add README Off, No .gitignore, No license, and the Create repository button](Git_img/s26_43.png)

## 27. Push local repository to GitHub III

1. In Source Control: hover over the CHANGES heading, and click ⋯ → Remote → Add Remote…
2. Paste the SSH address and press Enter. Name the remote `origin`The name that the repository on the droplet gives its link to the repository on GitHub. Git commands can then say `origin` instead of the address `git@github.com:your-username/dvbi.git` So `origin` is not the name of the repository: `dvbi` is its name on GitHub, `origin` is the name of the link to it Any name would do, but `origin` is the convention: `git clone` also names the remote it clones from `origin` and press Enter
3. Click ”Publish Branch”Like `git push -u origin main`: pushes the branch `main` to GitHub `-u` makes `main` on the droplet track `main` on GitHub, so later Sync, Pull and Push know where to go In the terminal, the commands that GitHub shows under ”Quick setup” do the same: `git remote add origin ...` and `git push -u origin main`: Positron pushes `main` to GitHub
4. On GitHub, your files are now in the repository, but not `postgres/.env`It is in `.gitignore`. Git stores files, not folders, so the folder `postgres`, which only holds the `.env`, is missing as well

![The private repository dmdvben/dvbi on GitHub after the push: dash, python, .gitignore and compose.yaml from the commit First commit of the dvbi project, and no postgres folder](Git_img/s27_44.png)

![The ⋯ menu of Source Control with Pull, Push, Clone, Checkout to, Fetch, Commit, Changes, Pull Push, Branch, Remote, Stash and Tags; the Remote submenu shows Add Remote and Remove Remote](Git_img/s27_45.png)

![The Add Remote input with git@github.com:dmdvben/dvbi.git pasted, and the item Add remote from URL](Git_img/s27_46.png)

![Source Control after the first commit with the Publish Branch button](Git_img/s27_47.png)

## 28. Resolving a conflict with Positron

- Previously, we saw a merge conflict when merging two branches on GitHub
- Now: a conflict between your local branch on the droplet and the same branch on GitHub, because both have new commits that change the same line
- Then you cannot push from the droplet. Instead, you first pull the changes from GitHub, resolve the conflict on the droplet, make a merge commit, and finally push
  - `pull.rebase false` (slide 20) makes git merge the branches when you pull: the default merge strategy
- Positron’s ”Sync Changes” button pulls and pushes in one click
- Positron does not check GitHub for new commits by itself: pull before you start working (⋯ → Pull)

## 29. Example of a conflict (1/2)

Start: on the droplet, create the file `notes.txt` in `/root/dvbi` and write the line ”Our database: PostgreSQL”. Commit it and push it to GitHub (⋯ → Push), so the droplet and GitHub agree

main on GitHub (remote)

![GitHub's editor for notes.txt in main with the line Our database: PostgreSQL 18](Git_img/s29_48.png)

*1. On GitHub, someone (or you, in the browser) edits the line and commits it: ”PostgreSQL 18”*

main on the droplet (local)

![Positron's editor with notes.txt, modified: Our database: PostgreSQL in a Docker container](Git_img/s29_49.png)

*2. On the droplet, you edit the same line in Positron and commit it: ”in a Docker container”*

*3. You push (⋯ → Push): GitHub has a commit that the droplet does not have, so git refuses*

![Positron's error dialog: Can't push refs to remote. Try running Pull first to integrate your changes. With the buttons Open Git Log, Show Command Output and Cancel](Git_img/s29_50.png)

## 30. Example of a conflict (2/2)

*4. Pull (⋯ → Pull): git cannot merge the line, and lists notes.txt under ”Merge Changes”*

![Positron after the pull: Source Control with the message Merge branch 'main' of github.com:dmdvben/dvbi, the Continue button and notes.txt under Merge Changes; the editor shows <<<<<<< HEAD (Current Change), Our database: PostgreSQL in a Docker container, =======, Our database: PostgreSQL 18, >>>>>>> b60917981e0828c03bd1ef160bfbd1e53f152466 (Incoming Change), with the links Accept Current Change, Accept Incoming Change, Accept Both Changes and Compare Changes](Git_img/s30_51.png)

*<<<<<<< HEAD (Current Change)*: the start of the conflict: your commit on the droplet

`=======`: separates the two versions of the line

*>>>>>>> b609179… (Incoming Change)*: the end of the conflict: the commit from GitHub (its hash)

Click Accept Current, Incoming or Both Changes, or edit the lines by hand

*5. Edit the line, save, stage the file (+) and click Continue: Positron makes the merge commit*

![Source Control with notes.txt under Staged Changes and the Continue button enabled; the editor shows the resolved line Our database: PostgreSQL 18 in a Docker container](Git_img/s30_52.png)

*6. Sync Changes: GitHub now has the merged line*

![notes.txt on GitHub after the sync: the latest commit is Merge branch 'main' of github.com:dmdvben/dvbi, and the line reads Our database: PostgreSQL 18 in a Docker container](Git_img/s30_53.png)

## 31. Cloning a repository

1. In the terminal of the Positron window connected to your droplet, go to the folder where you want the new repository, e.g. `cd /root`
2. Find the repository’s link on GitHub: click Code, and copy the HTTPS link
  - Public repositories can be cloned over HTTPS without a key. For your own private repositories, use the SSH link
3. In the terminal, run `git clone [link to repository]`, for example:
`git clone https://github.com/jakevdp/PythonDataScienceHandbook.git`
(the Python Data Science Handbook: the whole book as Jupyter notebooks)
4. The repository is downloaded as a new folder in the current folder

- Assignment: Clone the repository at https://github.com/datasets/gdp into a folder you call ”test_cloning”. It holds the GDP of all countries (`data/gdp.csv`), and the Python script that downloads the data from the World Bank’s API (`scripts/process.py`)

![GitHub's Code menu for datasets/gdp: Local, Clone with HTTPS selected and the link https://github.com/datasets/gdp.git](Git_img/s31_54.png)

## 32. Collaborating

- If you wish to collaborate with fellow students, then you can do the following
  1. One person creates the repository on GitHub
  2. The person who creates the repository invites the other students: Repository → Settings → Collaborators → Add people
  3. The other students accept the invitation (in the email from GitHub, or via the inbox icon at the top right on GitHub)
  4. The other students clone the repository to their droplet with the SSH link: their own SSH key works, once they are collaborators
    - Clone into a new folder, as everybody already has a `/root/dvbi`: e.g. `mkdir /root/collab`, `cd /root/collab` and then `git clone git@github.com:[owner]/dvbi.git`
- The clone has no `postgres/.env`, as it is ignored. Commit a `postgres/.env.example` with the names of the variables and made-up values, so others can create their own `.env`
- Assignment: Share your dvbi repository with one other student. Then push a change (e.g. to `notes.txt`), and check if your fellow student can pull the change

![GitHub's header icons: the + menu, issues, pull requests, repositories, the inbox and the profile picture](Git_img/s32_55.png)

*The inbox at the top right on GitHub*

## 33. Practical advice on the use of GIT

- Use branches to work on new features or bug fixes
- Make regular commits – not one large commit in the end
- Make the commit messages meaningful so collaborators can understand what has been done
- Do a pull before a push – this ensures you have the latest code local
- If you have a conflict, resolve it as quickly as possible
- Never commit secrets: add files like `.env` to `.gitignore` before your first commit
- As ”Pull requests” are not inherently a Git feature, you can work on a separate branch and, when done, then go to Github and make a Pull Request
