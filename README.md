# DevOps Assignment Flask API

A clean, modular Python Flask API project for demonstrating software testing with `pytest`, containerized execution with Docker, and automated CI using GitHub Actions.

This project currently includes Flask, pytest, Docker support, and a GitHub Actions CI/CD pipeline. Docker image publishing and deployment are intentionally not included yet.

## Project Structure

```text
devops-project/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── __init__.py
│   ├── errors.py
│   └── routes.py
├── tests/
│   ├── conftest.py
│   └── test_routes.py
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
├── requirements.txt
└── wsgi.py
```

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | Returns API health/status JSON |
| `GET` | `/add/<int:a>/<int:b>` | Returns the sum of two integers |

## Prerequisites

- Python 3.11 or newer recommended
- `pip`

## Setup

From the project directory:

```bash
cd "/Users/mohammadadnanali/Desktop/Semester 2/Software Eng/Assignmnet/devops-project"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run the API

```bash
flask --app wsgi run --debug
```

The API will be available at:

```text
http://127.0.0.1:5000
```

Example requests:

```bash
curl http://127.0.0.1:5000/
curl http://127.0.0.1:5000/add/10/20
curl http://127.0.0.1:5000/add/-5/3
```

## Run Tests

```bash
pytest
```

For verbose output:

```bash
pytest -v
```

## Build Docker Image

```bash
docker build -t devops-flask-api:latest .
```

## Run Docker Container

```bash
docker run --rm -p 5001:5001 --name devops-flask-api devops-flask-api:latest
```

The containerized API will be available at:

```text
http://127.0.0.1:5001
```

Example Docker-backed requests:

```bash
curl http://127.0.0.1:5001/
curl http://127.0.0.1:5001/add/10/20
```

## Docker Design Notes

- `gunicorn` is used instead of Flask's development server because it is a production-grade WSGI HTTP server with worker process management.
- `python:3.11-slim` is used to keep the image smaller while still relying on an official Python base image.
- A non-root `appuser` runs the application inside the container to reduce the impact of a potential container compromise.
- Port `5001` is exposed and mapped to avoid conflicts with other local services that commonly use port `5000`.

## CI/CD Pipeline

The GitHub Actions workflow is defined at:

```text
.github/workflows/ci.yml
```

The pipeline runs automatically on every push to the repository.

### Pipeline Stages

| Stage | Purpose |
| --- | --- |
| Checkout code | Pulls the latest repository contents into the GitHub Actions runner. |
| Set up Python 3.11 | Installs Python 3.11 and enables pip dependency caching using `requirements.txt`. |
| Install dependencies | Installs Flask, Gunicorn, pytest, and all required Python packages. |
| Run pytest | Executes the test suite and fails the pipeline if any test fails. |
| Build Docker image | Builds the Docker image locally inside the runner to validate the Dockerfile. |

The Docker image is built only inside the CI runner and is not pushed to Docker Hub.

### Trigger the Pipeline

Commit and push changes to GitHub:

```bash
git add .
git commit -m "Add GitHub Actions CI pipeline"
git push origin main
```

If your repository uses a different default branch, replace `main` with that branch name.

You can view the pipeline result in GitHub under:

```text
Repository -> Actions -> CI/CD Pipeline
```

### Why CI/CD Is Important

CI/CD is important in DevOps because it automates validation of every code change. Continuous Integration helps detect broken tests, dependency issues, and Docker build problems early. This improves reliability, reduces manual verification effort, and creates a repeatable foundation for future delivery stages such as image publishing, staging deployment, and production deployment.

## Notes

- The application uses a Flask app factory in `app/__init__.py`.
- Routes are isolated in `app/routes.py` using a Flask blueprint.
- Error responses are JSON-formatted in `app/errors.py`.
- Tests use Flask's built-in test client and do not require the server to be running.
- Docker runs the application through `gunicorn` using the WSGI entry point in `wsgi.py`.
- GitHub Actions validates tests and Docker image builds on every push.
