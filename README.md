# String Analyzer API

A simple RESTful service that analyzes strings, computes their properties, and allows filtering (including natural language queries).
Built for Backend Wizards — Stage 1 Task ✨



## 🚀 Overview

The String Analyzer Service allows users to analyze text strings and retrieve their computed characteristics, such as:

- Length

- Palindrome status

- Unique character count

- Word count

- SHA-256 hash

- Character frequency map

It also supports advanced filtering (including natural language filters) to retrieve stored strings based on specific criteria.


## 🧩 Features

✅ Analyze any string and compute its properties

✅ Retrieve single or multiple strings

✅ Delete existing string records

✅ Filter stored strings with query parameters

✅ Natural language-based filtering

✅ Graceful error handling with meaningful responses



## 🧱 Tech Stack

Language: Python 3*

Framework: Flask

Hashing: SHA-256 (via hashlib)

Runtime Storage: In-memory dictionary (LOCAL_MAPPING)

Deployment Ready: Can be hosted on Railway, Render, Heroku, etc.


##  Dependencies

List of dependencies available at: [Dependecies](https://github.com/wiseman-umanah/HNG-stage-1/blob/master/requirements.txt)

### How to install

Run

```bash
	git clone https://github.com/wiseman-umanah/HNG-stage-1.git
	cd HNG-stage-1
	python3 -m venv .venv
	source .venv/bin/activate
	pip3 install -r requirements.txt
```

### Run project locally

```bash
	python3 -m app
```

for deployment run, `gunicorn app:app`

