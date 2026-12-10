# 2 · Images, build cache, fixing a Dockerfile

## Exercise 6 · Build your own image

Goal: write a Dockerfile, build it with a name and tag, and run it in different ways.

1. Make the folder and the files:

```
mkdir -p /root/ex/img && cd /root/ex/img
cat > hello.py <<'EOF'
import os
import pandas as pd
df = pd.DataFrame({"city": ["Aarhus", "Odense"], "sales": [120, 80]})
print(df)
print("COLOR =", os.environ.get("EX_COLOR", "not set"))
EOF
echo "pandas" > requirements.txt
```

2. Write `/root/ex/img/Dockerfile` (in Positron) that:
   - starts from `astral/uv:python3.14-trixie-slim`,
   - installs the Linux program `curl` with apt-get,
   - copies `requirements.txt` into the image and installs its packages with uv,
   - copies `hello.py` to `/app/hello.py`, sets `/app` as the working directory,
   - runs `python hello.py` by default.
3. Build it as `ex-py` with the tag `1.0.0`. Then `docker image ls`.
4. Run it once and let the container delete itself afterwards. Run it again with `EX_COLOR=blue`.
5. Run it with another command instead of the default: print the pandas version with `python -c "…"`.
6. Run it as a container that keeps running (named `ex-pybox`), then run `hello.py` in it with `docker exec`. Which working directory does `docker exec` use here, and why?
7. Try `docker rmi ex-py:1.0.0` while `ex-pybox` exists. Read the error.

Check: the table with Aarhus/Odense is printed; `COLOR = blue` in the second run.

Tidy: `docker rm -f ex-pybox` (keep the image: exercises 7 and 9 use it)

## Exercise 7 · Build cache: predict, then check

Goal: know which steps are `CACHED` after a change. Build every time with `docker image build --tag ex-py:1.0.0 .` in `/root/ex/img`.

For each change, **first write down** which steps you expect to run again, then build and compare with the `CACHED` lines.

| Change | Your prediction | Result |
|---|---|---|
| A. Nothing changed, build again | | |
| B. Add `# my image` as a new first line | | |
| C. Change the text in `hello.py` (add a `print`) | | |
| D. Add `plotly` as a new line in `requirements.txt` | | |
| E. Add `tree` to the `apt-get install` line | | |
| F. Build again without `--tag` (`docker image build .`), then `docker image ls -a` | | |

Then:

1. Remove the dangling image(s) from F.
2. Why should `COPY hello.py` come **after** the `uv pip install` step and not before it?
3. How do you force a build without any cache?

Tidy: `docker image prune -f`

## Exercise 8 · Fix a broken Dockerfile (exam style)

A colleague wrote a Dockerfile for a script, but it doesn't work. Make the files:

```
mkdir -p /root/ex/fix/src /root/ex/fix/out && cd /root/ex/fix
cat > src/report.py <<'EOF'
import pandas as pd
import requests
print("pandas", pd.__version__, "| requests", requests.__version__)
df = pd.DataFrame({"week": [47, 48], "visitors": [310, 295]})
df.to_csv("/data/report.csv", index=False)
print("saved", len(df), "rows to /data/report.csv")
EOF
cat > dockerfile_broken <<'EOF'
FROM astral/uv:python3.14-trixie-slim

RUN apt-get update && apt-get install \
    curl

RUN uv pip install \
    pandas \
    reqests

COPY report.py /app/report.py
WORKDIR /app
CMD ["python", "report.py"]
EOF
```

1. Read the Dockerfile and the script **before** building. Write down every error you can find (there are 4, plus a reason why `docker image build --tag ex-report:1.0.0 .` won't even find the file).
2. Correct the file (keep its name) and build the image `ex-report:1.0.0`.
3. Run it so that `report.csv` ends up in `/root/ex/fix/out` on the droplet, and the container is removed afterwards.
4. Check with `cat /root/ex/fix/out/report.csv`.

Check: two data rows in `report.csv`; the script prints the pandas and requests versions.

Tidy: nothing (the image is removed in the final cleanup)
