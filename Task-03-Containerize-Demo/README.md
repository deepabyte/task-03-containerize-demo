
# Task 03 - Containerize Demo

## Project Overview
This project demonstrates a simulated data validation workflow using Python and Docker.

## Technologies Used
- Python 3
- Docker
- CSV
- VS Code

## Project Structure
- app/main.py - Main application
- app/validator.py - Data validation program
- input.csv - Original sample data
- output.csv - Validated output
- empty_input.csv - Empty input test
- invalid_input.csv - Invalid data test
- Dockerfile - Container configuration
- .dockerignore - Files excluded from Docker build

## Input Fields
1. run_id - Unique record identifier
2. stage - Processing stage
3. status - Record status
4. duration_seconds - Duration in seconds
5. version - Version information

## Validation Rules
- run_id must not be empty.
- stage must be received, processing, shipped or complete.
- status must be pending, open or closed.
- duration_seconds must contain digits only.
- version must be Version 1 to Version 5.

## Test Cases
T01 - Normal Input:
Expected: 24 valid records and 0 invalid records.

![T01 - Normal Input](evidence/T01.png)

T02 - Empty Input:
Expected: 0 valid records and 0 invalid records.

T03 - Invalid Status:
Expected: 0 valid records and 1 invalid record.

## Docker Configuration
The Dockerfile uses Python 3.12 slim.
A non-root user named appuser is created.
The application runs using the non-root user.

## Build and Run
docker build -t containerize-demo .

docker run --rm containerize-demo

## Validation Commands
docker run --rm -v "${PWD}:/workspace" containerize-demo python app/validator.py input.csv output.csv

## Assumptions
- All input data is synthetic.
- CSV fields follow the supplied data dictionary.
- Only the documented validation rules are applied.

## Limitations
- Docker execution requires Docker Engine.
- The container build and runtime must be tested in a working Docker environment.
- Only the supplied sample records are used.

## Conclusion
The project demonstrates CSV data validation and non-root Docker container configuration.
