# Extracting data from APIs

_Source: Extracting data from APIs.html — 28 slides_

## 1. Extracting data from API s

## 2. Application Programming Interface

- A way that computer programs can communicate with each other
- One program offering a service to other programs
- API specification: A description of how to communicate with the API
- Software that implements an API and its specification is *exposing* an API
- An API can be made of different parts, where it is possible to call each part (each endpoint)
  - The API specification explains how to call the different endpoints
- We will focus on web APIs
  - A web server is accessed by a client
  - The client sends a request in Hypertext Transfer Protocol (HTTP)
  - The client usually receives the answer in JavaScript Object Notation (JSON) or Extensible Markup Language (XML)

## 3. HTTP

- It is always the client initiating a request
- The server *serves* the data as requested by the client
- HTTP is “stateless”: No link between two requests being successively carried out on the same connection
  - Adding HTTP cookies to the workflow can allow requests to share the same context (e.g., adding items to an e-commerce shopping basket)
- Can handle basic authentication, to allow only specific users

## 4. API Terminology - I

- *The HTTP Method* specifies the overall type of action you want the resource to perform
  - We will only consider the methods GET and POST
- *The Base URL* is like the main entrance to the API
  - For example “https://planets-by-api-ninjas.p.rapidapi.com”
- *The Path* specifies what resource you’re looking for
  - For example “/v1/planets”
- The *endpoint = Base URL + path*
  - Example endpoint: “https://planets-by-api-ninjas.p.rapidapi.com/v1/planets”
  - The endpoint above can be used to extract information about planets

## 5. API Terminology - II

- *The Query Parameters* allow for additional filtering, sorting, or modifying of the response
  - Are visible in the URL as key-value pairs (e.g., `name=Mars`)
  - Example:
“https://planets-by-api-ninjas.p.rapidapi.com/v1/planets?name=Mars”
- The *Headers* provide metadata about the request
  - Information about authorization and the type of data being sent by the client (e.g., JSON or XML)
- The *Body* of a request can hold complex data
  - Typically uses JSON format to include various data types like text, numeric, and boolean

## 6. HTTP flow

1. The client opens a TCP connection
  1. Transmission Control Protocol (TCP) is one of the main internet protocols
2. The client sends an HTTP message
3. The client reads the response from the server
4. The client closes or reuses the connection for further requests

## 7. GET

- Requests a representation of the specified resource
- Should only be used to request data
- The request has no body
- The *parameters* of the request are made by modifying the URL
  - Provide information about what resource is being requested or how it is being requested
- *Headers* provide metadata about the request and can hold information about e.g. authorization or desired response format (e.g., JSON)
  - Their names are case-insensitive, their values are not
  - If not understood by the server, they will be ignored

## 8. Python on the droplet

- Positron runs our Python code on the machine its window is connected to: our droplet
- We set up the droplet as a *uv project* in the project folder
  - `pyproject.toml` lists the packages we use, and `uv.lock` their exact versions
  - `.venv` holds Python 3.14 (the version in our containers) and the packages. Ubuntu’s own Python (3.12) stays as it is
- One folder per lecture, with its own `data` folder: `13-apis` in this lecture
- In lecture 15, the python container gets the same packages

/root/dvbi project folder

- .venv/ Python 3.14 and the packages
- 13-apis/ this lecture
  - data/
  - api_examples.py
- dash/
- postgres/
- python/
- .gitignore
- .python-version
- compose.yaml
- main.py
- pyproject.toml the packages we use
- README.md
- uv.lock their exact versions

## 9. Install uv

Run the commands in the terminal of the Positron window that is connected to your droplet

1. Download and run the install script of uv:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
What the command does: `curl` downloads the install script from astral.sh, the makers of uv `-LsSf`: follow redirects (`L`), show no progress bar (`s`) but show errors (`S`), and stop if the server answers with an error (`f`) `| sh` hands the script to the shell, which runs it: the script puts the program `uv` in `/root/.local/bin`
2. Add the uv folder to `PATH``PATH` lists the folders where the terminal looks for programs. The install script put uv in `/root/.local/bin` This terminal set up its `PATH` when it started, before the install, so the folder is missing. Every new terminal finds uv by itself:
```bash
source $HOME/.local/bin/env
```
What the command does: `source` runs the file in this terminal. The file adds `/root/.local/bin` to `PATH`, the folders where the terminal looks for programs
3. Check that uv works:
```bash
uv --version
```
Prints the version of uv, e.g. uv 0.13.7

![Terminal: curl -LsSf https://astral.sh/uv/install.sh | sh prints downloading uv 0.13.7 x86_64-unknown-linux-gnu, installing to /root/.local/bin, uv, uvx, everything's installed!, and: To add $HOME/.local/bin to your PATH, either restart your shell or run: source $HOME/.local/bin/env (sh, bash, zsh) or source $HOME/.local/bin/env.fish (fish). Then source $HOME/.local/bin/env, and uv --version prints uv 0.13.7 (x86_64-unknown-linux-gnu).](Extracting data from APIs_img/s09_1.png)

## 10. Create the uv project

1. Go to the project folder:
```bash
cd /root/dvbi
```
2. Make the folder a uv project:
```bash
uv init --app --no-package --python 3.14
```
What the command does: `uv init` creates `pyproject.toml` (the project and its packages), `.python-version`, `main.py` (a small test program) and `README.md` in the folder you are in `--app --no-package`: a plain project of scripts `--python 3.14`: the version in our containers The files that are already there, such as `.gitignore`, stay as they are
3. Add the packages of this lecture:
```bash
uv add \
 requests \
 python-dotenv \
 pandas
```
What the command does: `uv add` writes the packages in `pyproject.toml`, and their exact versions in `uv.lock` Then it installs them, and the packages they need, in `.venv`. The first time, it also downloads Python 3.14 `\` continues the command on the next line, as in our Dockerfile (Docker II)
Sends HTTP requests, such as GET and POST, to APIs: the package of this lecture
Reads secrets, such as API keys, from a `.env` file (later in this lecture)
Data frames: tables of data, e.g. the data we get from an API

Later lectures add their packages the same way, with `uv add`

![Terminal: cd /root/dvbi, then uv init --app --no-package --python 3.14 prints Initialized project dvbi. Then uv add with requests, python-dotenv and pandas on lines of their own prints Using CPython 3.14.10, Creating virtual environment at: .venv, Resolved 11 packages in 130ms, Prepared 10 packages in 650ms, Installed 10 packages in 25ms, and the 10 packages with their versions: certifi, charset-normalizer, idna, numpy, pandas==3.1.1, python-dateutil, python-dotenv==1.2.4, requests==2.34.2, tzdata and urllib3.](Extracting data from APIs_img/s10_2.png)

## 11. Check the project

1. Run the test program that `uv init` made:
```bash
uv run main.py
```
What the command does: `uv run` runs a script with the project’s Python and packages. First it checks that `.venv` matches `uv.lock` `main.py` prints `Hello from dvbi!`
2. Keep `.venv` out of Git: add these lines at the end of `.gitignore`
```bash
# Virtual environments
.venv
```
`.venv` is large (about 100 MB) and made for the droplet. `pyproject.toml` and `uv.lock` go into Git, and `uv sync` makes the same `.venv` from them
3. Look in Source Control ![The Source Control icon](Extracting data from APIs_img/s11_3.png): `.venv` should not be listed

![Terminal: uv run main.py prints Hello from dvbi!](Extracting data from APIs_img/s11_4.png)

## 12. Run Python from Positron

1. In `/root/dvbi`, create the folders `13-apis` and `13-apis/data`, and the file `13-apis/api_examples.py`:
```python
import sys

import requests

print(sys.executable)
print(requests.__version__)
```
`sys` holds information about the Python that runs the code
Imports `requests`, the package we use in this lecture to send requests to APIs and receive their responses An error here means that `requests` is not installed in the Python that runs the code
Prints the path of the Python program that runs the code
Prints the version of the `requests` package, which the package stores in `__version__`
2. Run lines 1-6. Check the Python at the top right: ![The session button at the top right of Positron: Python 3.14.10 (uv: dvbi)](Extracting data from APIs_img/s12_5.png)
  - Line 5 prints `/root/dvbi/.venv/bin/python`
3. Right-click `13-apis` in the Explorer → Set as Working Directory in Active ConsolePositron runs `import os; os.chdir('/root/dvbi/13-apis')` in the console. This sets the working directory for the code you run in the console Paths in the code are then relative to the working directory, so we don’t need full paths such as `/root/dvbi/13-apis/data/...` The top bar of the console shows the working directory, `~/dvbi/13-apis`, so you can see where relative paths start After a restart of Python, do it again: now `data/...` means `13-apis/data/...`

![Positron with 13-apis/api_examples.py: import sys, an empty line, import requests, an empty line, print(sys.executable) and print(requests.__version__). The console's top bar shows ~/dvbi/13-apis. The console says Python 3.14.10 (uv: dvbi) started, runs the four lines, prints /root/dvbi/.venv/bin/python and 2.34.2, and then runs import os; os.chdir('/root/dvbi/13-apis').](Extracting data from APIs_img/s12_6.png)

## 13. Investigate a request

In `api_examples.py`, under the lines from slide 12, build a request and look at it before it is sent:

```python
req = requests.Request("GET", "http://165.22.92.178:8080")
prepared = requests.Session().prepare_request(req)

print(prepared.method, prepared.url)
for name, value in prepared.headers.items():
    print(f"{name}: {value}")
```

`requests.Request` means `Request` from the `requests` package. With `import requests`, we write the package name, a dot and then the name of what we use from the package A request with the method GET and the URL of the course API, which I host for you: the IP address and port of my droplet, not yours It only describes the request: nothing is sent

Makes the request ready to send, with the headers that requests adds by itself. Still nothing is sent

Prints the method and the URL

Prints the headers, one per line as `name: value`

Console

```
GET http://165.22.92.178:8080/
User-Agent: python-requests/2.34.2
Accept-Encoding: gzip, deflate, zstd
Accept: */*
Connection: keep-alive
```

We use the GET method. requests adds `/` to the URL: the root path of the API

The software making the request: the package requests, version 2.34.2

We can unpack an answer that the API compresses with gzip, deflate or zstd

We, as the client, can handle any type of data the API sends to us

The connection stays open for further requests (step 4 of the HTTP flow)

The for loop

`prepared.headers` works like a dictionary, and `.items()` gives its entries as pairs of a name and a value:

| name | value |
|---|---|
| User-Agent | python-requests/2.34.2 |
| Accept-Encoding | gzip, deflate, zstd |
| Accept | */* |
| Connection | keep-alive |

The `for` loop takes the pairs one at a time. It puts the name in `name` and the value in `value`, and runs the indented line

The first time, `name` is `"User-Agent"` and `value` is `"python-requests/2.34.2"`. The f-string puts them in place of `{name}` and `{value}`, so the line prints `User-Agent: python-requests/2.34.2`

Then the next pair, and so on, until all four headers are printed

## 14. GET request with headers

Send a GET request with a path, a parameter and a header:

```python
url = "http://165.22.92.178:8080/fib"
params = {"n": 7}
headers = {"authorization": "DM_DV_123#!"}

response = requests.get(url, params=params, headers=headers)

print(response.request.url)
print(response.text)
```

Base URL (the address of the course API) + the path `/fib` The path takes the parameter `n` (an integer), and the API returns the corresponding Fibonacci number

The query parameters, as a dictionary. requests adds them to the URL: `?n=7`

The headers, as a dictionary. The API wants the course’s password in the header `authorization`

Performs the request: now it is sent, and Python waits for the answer `response` holds the answer of the API

The URL of the request that was sent, with the parameter

The body of the response as text (a string). We will later see other formats, e.g. JSON

Console

```
http://165.22.92.178:8080/fib?n=7
13
```

The path and the parameter in the URL

The actual result of our request: Fibonacci number 7

- Complete the steps from slides 8 to 14

## 15. Using rapidapi.com

- RapidAPI gathers thousands of APIs and serves them in a unified and centralized location
- Many of the APIs have a free plan with a lower rate limit
  - The rate limit specifies the number of requests you can make in a certain time interval
- When you subscribe to an API, RapidAPI gives you the information required to retrieve data from it

![The Rapid logo (RapidAPI).](Extracting data from APIs_img/s15_7.png)

## 16. Inspecting an API

![RapidAPI’s playground for Planets by API-Ninjas, not signed in. Left: the endpoint list with GET /v1/planets. Middle: the tabs Authorization, Headers, Params and Body, with the query parameter name set to Mars; below them the code snippet for Target Python and Client Requests: import requests; url = “https://planets-by-api-ninjas.p.rapidapi.com/v1/planets”; querystring = {“name”:“Mars”}; headers with x-rapidapi-key “Not Authorized” and x-rapidapi-host “planets-by-api-ninjas.p.rapidapi.com”; response = requests.get(url, headers=headers, params=querystring); print(response.json()).](Extracting data from APIs_img/s16_8.png)

The endpoints of the API. This API has only one, but other APIs have several

A standardized overview of how to call the endpoint: which headers, parameters and body to use. Here the parameter name is set to Mars

Code snippets in many languages and packages. Choose Target Python and Client Requests: the package we use. When you are signed in, the snippet holds your key

## 17. Your API key in a .env file

- RapidAPI gives you a personal key. A key is a secret, so it stays out of the code and out of Git, in a `.env` file
- Create the file `.env` in the project folder `/root/dvbi`:
.env
```bash
# My API keys
RAPIDAPI_KEY=paste-your-key-here
```
- The line `.env` in `.gitignore` (Git lecture) keeps the file off GitHub
- In Python, read the file and get the key:
```python
import os

from dotenv import load_dotenv

load_dotenv(override=True)
rapidapi_key = os.environ["RAPIDAPI_KEY"]
```
`os` gives Python access to the environment variables: settings, such as `PATH`, that a program gets when it starts
`load_dotenv` comes from the package python-dotenv
Finds `.env` in the folder you work in or a folder above it (here `/root/dvbi`), and adds each `NAME=value` line to the environment variables `override=True`: when you change the key in `.env`, the new key counts once you run the line again
The key, as text. We give it to the API in the headers of the request, instead of writing it into the code

/root/dvbi project folder

- 13-apis/
  - api_examples.py
- .env your API keys
- .gitignore

## 18. Setting up the request in Python

RapidAPI’s Python snippet, with your key from `.env` (slide 17):

```python
url = "https://planets-by-api-ninjas.p.rapidapi.com/v1/planets"
params = {"name": "Mars"}
headers = {
    "x-rapidapi-key": rapidapi_key,
    "x-rapidapi-host": "planets-by-api-ninjas.p.rapidapi.com",
}

response = requests.get(url, params=params, headers=headers)
planets = response.json()
print(planets)
```

The endpoint: the base URL + the path `/v1/planets`

The query parameter `name`, as a dictionary. requests adds it to the URL: `?name=Mars` RapidAPI’s snippet (slide 16) calls this dictionary `querystring`, since the part of the URL after `?` is called the query string. We call it `params`, like the argument of `requests.get`

Your key, from `.env` (slide 17)

Tells RapidAPI which of its APIs we call

Constructs the request and sends it

The body of the response is JSON: `.json()` turns it into Python lists and dictionaries

Prints what the API knows about Mars

The list and its dictionaries

`.json()` turns each `[ ]` in the JSON into a Python list and each `{ }` into a dictionary. The API answers with a list of the planets that match the parameters, one dictionary per planet:

The response in JSON format.

The labels show how Python converts each part

[

JSON array → Python list

{

JSON object → Python dictionary: one planet

"name": "Mars",

"mass": …,

"radius": …,

…

}

]

Here the list holds one dictionary: Mars. `planets[0]` gets it from the list (Python counts from 0), and `planets[0]["mass"]` gets the value of `"mass"` from that dictionary

- Go to exercises 1, 2, and 3

## 19. Interpreting the response I

The path `responses` answers in different formats: set the parameter `format` to `string`, `json`, `html` or `xml`

```python
url = "http://165.22.92.178:8080/responses"
params = {"format": "string"}
headers = {"authorization": "DM_DV_123#!"}

response = requests.get(url, params=params, headers=headers)

print(response.status_code, response.reason)
print(response.headers["Content-Type"])
print(response.text)
```

Another path of the course API

The format of the answer: `string`, `json`, `html` or `xml`

Sends the request

The status code of the response, and its meaning

`response.headers` holds the headers of the response. `Content-Type` tells the format of the body

The body, as text

Console

```
200 OK
text/plain
This is a string response
```

The request was processed without errors

The type of content we receive is `text/plain`. Hence we read the body as text, with `response.text`

The body of the response

## 20. Interpreting the response II

- We interpret the body according to its format, which the header `Content-Type` gives

| When the response is | Read the body with | and get |
|---|---|---|
| a string ( text/plain ) | response.text | a string |
| HTML ( text/html ) | BeautifulSoup(response.text, "html.parser") BeautifulSoup comes from the package beautifulsoup4: uv add beautifulsoup4 , then from bs4 import BeautifulSoup "html.parser" : the HTML parser that comes with Python soup = BeautifulSoup(...) , then soup.find("body").text gives the text in the tag body | the HTML’s tags, which we can search |
| XML ( application/xml ) | ET.fromstring(response.text) ET comes with Python, nothing to install: import xml.etree.ElementTree as ET root = ET.fromstring(...) gives the outer element, and root.text the text in it | the XML’s elements, which we can search |
| JSON ( application/json ) | response.json() | Python dictionaries and lists |
| something else, e.g. a picture | response.content | bytes |

- Go to exercise 4

## 21. POST

- In addition to headers and possible parameters, a POST request has a *body*. We include a Payload in the Body
- The Payload can be complex data originating from e.g., a pandas data frame
  - We could, for example, have a function behind the API, in any language (the course API runs R). The function could receive a payload of complex data, process the data with e.g., a machine learning algorithm, and send the results back as a response
- A POST request can alter a resource on the server (but does not need to)
  - E.g., posting a blog or creating a user

## 22. POST request with body in JSON format

```python
url = "http://165.22.92.178:8080"
payload = {"x": [1, 2, 3], "y": ["a", "b", "c"]}
print(payload)

req = requests.Request("POST", url, json=payload)
prepared = requests.Session().prepare_request(req)

print(prepared.method, prepared.url)
for name, value in prepared.headers.items():
    print(f"{name}: {value}")
print(prepared.body)
```

A Python dictionary: each key has a value, here a list

Prints the dictionary, as Python writes it

A POST request with the dictionary as its body: `json=payload` turns the dictionary into JSON

Makes the request ready, as on slide 13. Nothing is sent

Prints the method and the URL, then the headers, one per line

Prints the body of the request

Console

```
{'x': [1, 2, 3], 'y': ['a', 'b', 'c']}
POST http://165.22.92.178:8080/
User-Agent: python-requests/2.34.2
Accept-Encoding: gzip, deflate, zstd
Accept: */*
Connection: keep-alive
Content-Length: 38
Content-Type: application/json
b'{"x": [1, 2, 3], "y": ["a", "b", "c"]}'
```

The dictionary, as Python prints it

POST, the method set when running `req = requests.Request("POST", url, json=payload)`

The size of the body: 38 bytes

The API is told that we send data in JSON format

This is the body of our request: the dictionary in JSON format `b'...'`: the body is bytes, the form in which it is sent. A byte is 8 bits (0s and 1s), enough for one character such as `{` or `x` (instead of bytes, the body could also have been a string, `'...'` without the `b`)

From dictionary to JSON

The dictionary in Python format (the first line in the console).

The labels show how each part becomes JSON

{

Python dictionary → JSON object

'x': **[**1, 2, 3**]**,

Python list → JSON array

'y': **[**'a', 'b', 'c'**]**

Python list → JSON array

}

`json=payload` does the opposite of `.json()` (slide 18): it writes the dictionary as JSON. The structure stays the same: the dictionary is written with `{ }`, each list with `[ ]`, and all text in double quotes. The body holds the JSON on one line: the last line in the console

## 23. Example of processing complex data

```python
import numpy as np
import pandas as pd

# Simulate data
rng = np.random.default_rng(seed=1)
n = 100
x1 = rng.normal(size=n)
x2 = rng.normal(size=n)
x3 = rng.normal(size=n)
y = 2 * x1 + 3 * x2 + 2 * x3 + rng.normal(size=n)
df = pd.DataFrame({"y": y, "x1": x1, "x2": x2, "x3": x3}).round()

# Send the data to the API
url = "http://165.22.92.178:8080/lm"
headers = {"authorization": "DM_DV_123#!"}
payload = df.to_dict(orient="list")
response = requests.post(url, json=payload, headers=headers)
print(response.json())
```

numpy makes the random numbers. It came with pandas Imports belong at the top of the file, under `import requests`

pandas makes the data frame

A random number generator. `seed=1` gives the same numbers every time, so you get the result below

100 observations: the API takes at most 100

Simulate 3 independent variables, each with 100 draws from a standard normal distribution

Simulate 3 independent variables, each with 100 draws from a standard normal distribution

Simulate 3 independent variables, each with 100 draws from a standard normal distribution

The dependent variable: it depends on x1, x2 and x3, plus random noise

Arrange the simulated data in a data frame. `.round()` rounds to whole numbers

The path `lm` (linear model) estimates a regression of `y` on the other columns

We transform the data frame to a dictionary with one list per column, `{"y": [...], "x1": [...], ...}`, and `json=` transforms it to JSON

Sends a POST request with the data as its body

View the result. It is returned as JSON, and `.json()` turns it into a Python dictionary

Console

```
{'(Intercept)': -0.0866, 'x1': 1.9995, 'x2': 2.7203, 'x3': 1.8869}
```

The estimated coefficients of a regression of y on x1, x2 and x3: the intercept, and one for each variable

Making the data frame

`pd.DataFrame(...)` makes a table from the dictionary in its parentheses. Each key, e.g. `"y"`, becomes a column name, and its value, the 100 numbers in `y`, becomes the column:

|  | y | x1 | x2 | x3 |
|---|---|---|---|---|
| 0 | 1.801411 | 0.345584 | -0.651281 | 1.828430 |
| 1 | 8.112881 | 0.821618 | 0.862445 | 2.020073 |
| … | … | … | … | … |
| 99 | -2.406676 | 0.332814 | -1.065125 | -0.309688 |

Then `.round()` rounds every value of the new table to a whole number, since its parentheses are empty: 1.801411 becomes 2.0, 0.345584 becomes 0.0, and so on. `df` gets the rounded table

- `df.round()` is a method: a function that belongs to the data frame. It works on the data frame before the dot
- `round(2.7)` is a function: the data goes in the parentheses, as an argument. It gives `3`

## 24. Sending a POST request to Google translate

As RapidAPI’s snippet on the right, with our own text and your key from `.env`:

```python
url = "https://google-translate113.p.rapidapi.com/api/v1/translator/text"
payload = {"from": "en", "to": "da", "text": "Hello, world!"}
headers = {
    "x-rapidapi-key": rapidapi_key,
    "x-rapidapi-host": "google-translate113.p.rapidapi.com",
}

response = requests.post(url, json=payload, headers=headers)
result = response.json()
print(result["trans"])
```

The endpoint translateText: it translates one text

The body: translate the text from English (`en`) to Danish (`da`)

Your key, from `.env` (slide 17)

Tells RapidAPI which of its APIs we call

A POST request, with the dictionary as JSON body

The result is given in JSON, and `.json()` turns it into a Python dictionary

We get a value from a dictionary with its key in square brackets: `result["trans"]` is the translation

Console

```
Hej verden!
```

![The API's icon on RapidAPI: a black card with a white G next to a grey card with a translation sign.](Extracting data from APIs_img/s24_9.png)

On rapidapi.com, search for `google translate` and choose **Google Translate** by Hark Translate, with this icon (other APIs have similar names).
Choose the free plan

![RapidAPI’s code snippet for Google Translate’s translateText, Target Python and Client Requests: import requests; url = “https://google-translate113.p.rapidapi.com/api/v1/translator/text”; payload with from “auto”, to “en”, quality “auto-llm” and a Spanish text; headers with x-rapidapi-key “Not Authorized”, x-rapidapi-host “google-translate113.p.rapidapi.com” and Content-Type “application/json”; response = requests.post(url, json=payload, headers=headers); print(response.json()).](Extracting data from APIs_img/s24_10.png)

## 25. Exercises

1. Go to rapidapi.com and create a user
2. Search for and enter into the “Planets by API-Ninjas” API
  - Choose the free plan
  - Go to “Endpoints”
3. Use your key from `.env` (slide 17) to make a request to “Planets by API-Ninjas” with the parameter “name” set to “Venus”.

## 26. Exercises

1. Modify the following Python code:
```python
url = "http://165.22.92.178:8080/responses"
params = {"format": "string"}
headers = {"authorization": "DM_DV_123#!"}

response = requests.get(url, params=params, headers=headers)

print(response.headers["Content-Type"])
print(response.text)
```
Such that you
  - get a response in JSON (by changing the value of the “format” parameter) and interpret the response correctly.
  - install Beautiful Soup (slide 20) with uv: in the terminal, in the project folder `/root/dvbi`, run `uv add beautifulsoup4`.
  - get a response in HTML and interpret the response correctly.
  - get a response in XML and interpret the response correctly.

## 27. Exercises

1. Send an API request with the following specifications
  - URL: “http://165.22.92.178:8080”
  - Path: “lm”
  - Include a header where “authorization” is set to the value “DM_DV_123#!”
  - Include a request body in JSON format. The body should be specified as follows
    - Simulate data as in slide 23, but now only include y, x1, and x2 in the data frame, and simulate with only 70 observations.
    - Turn the data frame into a dictionary with `df.to_dict(orient="list")`, and give the dictionary to `json=` in `requests.post()`.
  - Confirm the response (which is delivered in JSON format) gives three numbers.

## 28. Exercises

1. Subscribe to the Google Translate API from RapidAPI
2. In the Google Translate API utilize the endpoint “detectLanguage”.
  - Write a sentence in your native language and let the “detectLanguage” endpoint determine the language of your sentence.
  - Inspect the response to your request: Which language did Google Translate detect, and what is the trust level?
