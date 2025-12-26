# GitHub Gists API

A simple, lightweight REST API built using Python and Flask that fetches and returns publicly available GitHub Gists for a given user.  
The application includes automated tests and is packaged as a Docker container listening on port `8080`.

---

## Overview

This project exposes an HTTP endpoint that accepts a GitHub username and returns a list of the user’s public GitHub gists.  
It demonstrates API development, external API integration, automated testing and containerization.

---

## Features

- Fetches public GitHub gists for a given user
- Simple and clean REST API design
- Handles invalid users gracefully
- Automated tests using pytest
- Dockerized application listening on port 8080

---

## Tech Stack

- **Python 3.10**
- **Flask** – lightweight web framework
- **Requests** – HTTP client for GitHub API
- **Pytest** – automated testing
- **Docker** – containerization

---

## Project Structure

```

.
├── app.py              # Flask application
├── test_app.py         # Automated tests
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker build configuration
└── README.md

```

---

## API Specification

### Endpoint

```

GET /<username>

```

### Example Request

```

GET /octocat

````

### Successful Response (HTTP 200)

```json
[
  {
    "id": "aa5a315d61ae9438b18d",
    "url": "https://gist.github.com/octocat/aa5a315d61ae9438b18d",
    "description": "Hello World Examples"
  }
]
````

### Error Response (HTTP 404)

```json
{
  "error": "User not found"
}
```

---

## Running the Application Locally

### Prerequisites

* Python 3.10+
* pip

### Steps

1. Clone the repository

```bash
git clone https://github.com/<your-username>/github-gists-api.git
cd github-gists-api
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Start the application

```bash
python app.py
```
![alt text](image.png)

The application will be available at:

```
http://localhost:8080
```
---

## Testing the API

### Using Browser

```
http://localhost:8080/octocat
```
![](image-1.png)

### Using curl

```bash
curl http://localhost:8080/octocat
```

---

## Running Automated Tests

```bash
pytest
```

Expected output:

```
1 passed in X.XXs
```
![alt text](image-2.png)
---

## Running with Docker

### Build Docker Image

```bash
docker build -t github-gists-api .
```

### Run Docker Container

```bash
docker run -p 8080:8080 github-gists-api
```

### Test the API

```bash
curl http://localhost:8080/octocat
```
---

