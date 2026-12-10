# 2 · APIs with requests

## Terms (lecture 13)

| Term | Meaning | Example |
|---|---|---|
| API | A way for programs to talk to each other: one program offers a service to others | the course API |
| API specification | The description of how to call the API (endpoints, method, headers, parameters, body) | the endpoint table in the exam |
| HTTP | The protocol of web APIs. The client always starts; the server answers. **Stateless**: no link between two requests (cookies can add one) | |
| Method | The type of action: **GET** (request data, no body) or **POST** (sends a body; can change something on the server) | `requests.get`, `requests.post` |
| Base URL | The main entrance of the API | `http://165.22.92.178:8080` |
| Path | Which resource | `/fib` |
| Endpoint | Base URL + path | `http://165.22.92.178:8080/fib` |
| Query parameters | Key-value pairs after `?` in the URL; filter or modify the answer | `?n=7` |
| Headers | Metadata about the request: authorization, the type of data sent. Names are case-insensitive, values are not | `authorization: DM_DV_123#!` |
| Body | Complex data sent with the request, typically JSON (the *payload*) | `{"x": [1, 2, 3]}` |
| JSON | The usual answer format: objects `{ }` become dictionaries, arrays `[ ]` become lists | |
| Rate limit | How many requests you may send per time interval (e.g. on RapidAPI's free plans) | |

HTTP flow: the client opens a TCP connection → sends the HTTP message → reads the response → closes or reuses the connection.

## GET template

```python
import requests

url = "http://165.22.92.178:8080/fib"         # base URL + path
params = {"n": 7}                              # query parameters -> ?n=7
headers = {"authorization": "DM_DV_123#!"}     # the key the API wants

response = requests.get(url, params=params, headers=headers)

print(response.status_code, response.reason)   # 200 OK
print(response.request.url)                    # .../fib?n=7: what was sent
print(response.text)                           # 13
```

## POST template (JSON body)

```python
url = "http://165.22.92.178:8080/lm"
headers = {"authorization": "DM_DV_123#!"}
payload = {"y": [1, 2, 3, 5, 4], "x1": [1, 2, 3, 4, 5]}   # a dictionary

response = requests.post(url, json=payload, headers=headers)
print(response.json())          # {'(Intercept)': 0.3, 'x1': 0.9}
```

- `json=payload` turns the dictionary into JSON and adds the header `Content-Type: application/json`. It is the opposite of `.json()`.
- A POST can also take `params=` (query parameters) next to `json=`: `requests.post(url, params=params, json=payload, headers=headers)`.
- A data frame as body: `payload = df.to_dict(orient="list")` gives `{"col": [values], ...}`.
- A list as a value: `{"which_name": ["Ada", "Grace"]}` is a dictionary whose value is a list.

## Look at a request before sending it

```python
req = requests.Request("POST", url, json=payload, headers=headers)
prepared = requests.Session().prepare_request(req)    # nothing is sent
print(prepared.method, prepared.url)
for name, value in prepared.headers.items():
    print(f"{name}: {value}")
print(prepared.body)                                  # b'{"y": [1, 2, ...]}'
```

## Read the response by its Content-Type

`response.headers["Content-Type"]` tells the format of the body.

| Content-Type | Read with | You get |
|---|---|---|
| `text/plain` | `response.text` | a string |
| `application/json` | `response.json()` | dictionaries and lists |
| `text/html` | `BeautifulSoup(response.text, "html.parser")` (`uv add beautifulsoup4`; `from bs4 import BeautifulSoup`) | tags: `soup.find("body").text` |
| `application/xml` | `ET.fromstring(response.text)` (`import xml.etree.ElementTree as ET`, nothing to install) | elements: `root.text`, `root.tag` |
| anything else (a picture) | `response.content` | bytes |

The course API's `/responses?format=…` (`string`, `json`, `html`, `xml`) answers in each format: `{"message": "This is a JSON response"}`, `<html><body>This is an HTML response</body></html>`, `<?xml …?><response>This is an XML response</response>`.

## Getting values out of JSON

```python
data = response.json()              # e.g. {"week": 3, "winners": [12, 7]}
data.keys()                         # dict_keys(['week', 'winners'])
data["winners"]                     # [12, 7]
data["winners"][0]                  # 12 (Python counts from 0)
for key, value in data.items():     # every key with its value
    print(key, value)
```

A list of dictionaries (`[{"name": "Mars", ...}, ...]`): `planets[0]["mass"]`, or straight into a data frame: `pd.DataFrame(planets)`.

## Status codes

| Code | Meaning | Course API (tested) |
|---|---|---|
| 200 OK | Worked | |
| 400 Bad Request | The request is wrong | wrong/missing parameter name, or a value of the wrong type (`n=abc`) |
| 401 / 403 | Not authorised / forbidden (the usual codes for a bad key) | the course API does **not** use them |
| 404 Not Found | No such resource | wrong path, root path `/`, or wrong method (POST on a GET endpoint) |
| 429 Too Many Requests | Rate limit hit | (RapidAPI) |
| 500 Internal Server Error | The server failed | **missing or wrong `authorization` header**, or a body it can't use |

`response.raise_for_status()` turns a 4xx/5xx into a Python error, so a script stops instead of carrying on with an error page.

## API key in `.env` (lecture 13)

`.env` in the project folder (no quotes, no spaces around `=`):

```bash
# My API keys
COURSE_API_KEY=DM_DV_123#!
```

```python
import os
from dotenv import load_dotenv      # package python-dotenv

load_dotenv(override=True)          # .env -> environment variables
key = os.environ["COURSE_API_KEY"]  # KeyError if the name is not there
headers = {"authorization": key}
```

- `override=True`: a changed `.env` counts as soon as you run the line again.
- `.env` must be in `.gitignore`. Commit a `.env.example` with the names and made-up values, so others can make their own `.env`.
- `#` starts a comment in `.env` only at the start of a line or after a space. `KEY=abc#!` keeps `#!` (tested with python-dotenv).

## Errors in Python

| Error | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'requests'` | Wrong Python, or package not added | Pick `(uv: project)` at the top right of Positron; `uv add requests` |
| `KeyError: 'COURSE_API_KEY'` | `.env` not found or name differs | Check the name; `load_dotenv("/full/path/.env", override=True)` |
| `requests.exceptions.JSONDecodeError` | `.json()` on a body that isn't JSON (text, or an error page) | Print `response.status_code` and `response.text` first |
| `TypeError: 'Response' object is not subscriptable` | `response["winners"]`: forgot `.json()` | `data = response.json()`, then `data["winners"]` |
| `KeyError: 'winners'` | The key isn't in the JSON (error message instead, or another name) | `print(data)` / `data.keys()` |
| `ConnectionError … Max retries exceeded` | Wrong host/port, or no network | Check the base URL; `http` vs `https` |
| `MissingSchema: Invalid URL` | URL without `http://` | Write the full URL |

## RapidAPI (lecture 13, for completeness)

Third-party APIs on rapidapi.com: subscribe to the free plan, then take the *Target: Python, Client: Requests* snippet. Headers `x-rapidapi-key` (your key, from `.env`) and `x-rapidapi-host`. The snippet's `querystring` is our `params`.
