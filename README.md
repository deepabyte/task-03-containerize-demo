# Task 03 – Containerize Demo

## Project Overview
This project demonstrates containerization of a Python application using Docker. It includes CSV data validation, Docker configuration, and non-root user execution.

## Technologies Used
- Python
- Docker
- Dockerfile
- GitHub Actions
- CSV

## Project Structure
```text
Task-03-Containerize-Demo/
├── app/
│   ├── main.py
│   └── validator.py
├── evidence/
│   ├── T01.txt
│   ├── T02.txt
│   └── T03.txt
├── input.csv
├── empty_input.csv
├── invalid_input.csv
├── Dockerfile
├── .dockerignore
└── validation-template.csv
```

## Features
- CSV data validation
- Valid and invalid record identification
- Docker image creation
- Container execution
- Non-root user configuration
- Automated Docker workflow using GitHub Actions

## Docker Commands
Build the Docker image:

```bash
docker build -t containerize-demo ./Task-03-Containerize-Demo
```

Run the container:

```bash
docker run --rm containerize-demo
```

Verify non-root user:

```bash
docker run --rm --entrypoint id containerize-demo
```

## Non-root User Verification
The container is configured to run as `appuser` instead of the root user.

## GitHub Actions
GitHub Actions is used to automate Docker image building and container testing.

## Project Status
Docker build, container execution, and non-root user verification were completed successfully through GitHub Actions.
