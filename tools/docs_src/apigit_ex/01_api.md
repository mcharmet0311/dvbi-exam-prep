# 1 · A uv project and requests (exercises 1–5)

## Exercise 1: a uv project (10 min)

In the droplet terminal:

- a) Create the folder `/root/ex/ex-api`, go into it, and make it a uv project of plain scripts with Python 3.14.
- b) Add the packages `requests`, `python-dotenv` and `pandas`. Run the test program that `uv init` made.
- c) List all files, also the hidden ones. Which file holds the packages you asked for, and which one their exact versions? What is in `.venv`, and why does it not go to Git?
- d) Run `git status`. What did `uv init` do besides the project files? Look in `.gitignore`: which line keeps `.venv` out of Git? Is `.env` in it?
- e) In Positron, open the folder `/root/ex/ex-api`. Check the interpreter at the top right, and that `import sys; print(sys.executable)` prints the project's Python.

## Exercise 2: your first GET (10 min)

The course API has the endpoint below. Make the file `ex_requests.py` in `/root/ex/ex-api` and write the request.

| | `/fib` |
|---|---|
| Base URL | `http://165.22.92.178:8080` |
| Method | GET |
| Header | `authorization: DM_DV_123#!` |
| Query parameter | `n`: a whole number |
| Response | text: Fibonacci number n |

- a) Request Fibonacci number 7. Print the URL that was sent, the status code with its reason, the `Content-Type` of the response, and the body.
- b) What type is the body (`type(...)`)? Add 1 to the Fibonacci number.
- c) Request Fibonacci number 20.

## Exercise 3: break it on purpose (10 min)

Change one thing at a time in the request of exercise 2a, and write down the status code and the body:

- a) no header at all
- b) the parameter called `m` instead of `n`
- c) the path `/fibonacci` instead of `/fib`
- d) `requests.post` instead of `requests.get`
- e) `n` set to `"seven"`

Then:

- f) Which status code tells you that the **key** is wrong, and which one that the **path or method** is wrong? (Make a note in your cheatsheet: you will want it at the exam.)
- g) Add `response.raise_for_status()` after request a). What happens?
- h) Run `.json()` on the response of c), and `response["x"]` on any response. Which errors do you get, and what do they tell you?

## Exercise 4: response formats (15 min)

| | `/responses` |
|---|---|
| Method | GET |
| Header | `authorization: DM_DV_123#!` |
| Query parameter | `format`: `string`, `json`, `html` or `xml` |

- a) Request all four formats. For each, print the `Content-Type`.
- b) For each format, get out only the message (e.g. `This is a JSON response`), reading the body the right way for its format. For HTML you need Beautiful Soup: in the terminal, `uv add beautifulsoup4`.
- c) What Python type does `.json()` give here?

## Exercise 5: POST with a JSON body (10 min)

| | `/lm` |
|---|---|
| Method | POST |
| Header | `authorization: DM_DV_123#!` |
| Body | JSON: one key per variable, each with a list of numbers. The first key is the dependent variable |
| Response | JSON: the coefficients of a linear regression |

- a) Make this body as a Python dictionary and look at the request **before** sending it (`requests.Request` + `prepare_request`): method, URL, `Content-Type`, body.

| y | x1 | x2 |
|---|---|---|
| 3 | 1 | 0 |
| 5 | 2 | 1 |
| 7 | 3 | 0 |
| 10 | 4 | 1 |
| 11 | 5 | 0 |
| 14 | 6 | 1 |

- b) Send it. How many numbers do you get back, and what are they called?
- c) Make the same data as a pandas data frame and send that instead (turn it into a dictionary of lists first). Same result?
- d) Send the dictionary with `data=` instead of `json=`. What happens, and why?
