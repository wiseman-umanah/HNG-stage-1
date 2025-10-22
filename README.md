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

