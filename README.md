# Docker Compose Guestbook Mini Project

## Project Overview
A multi-container Guestbook web application built using Python Flask, PostgreSQL and Docker Compose. Users can submit their names through a web interface, and the data is stored persistently in a PostgreSQL database.

## Technologies Used
- Docker
- Docker Compose
- Python Flask
- PostgreSQL
- YAML
- Docker Networking
- Docker Volumes

## Architecture

Browser → Flask Web Container → PostgreSQL Database → Persistent Volume

## Key Features
- Custom Docker image using Python 3.12 Slim.
- Multi-container application deployment.
- Automatic service discovery through Docker networking.
- PostgreSQL health checks.
- Container startup dependency management.
- Persistent database storage using named volumes.
- Database verification using SQL queries.

## How to Run

1. Clone the repository.
2. Navigate to the project directory.
3. Run `docker compose up -d --build`.
4. Open `http://localhost:5000`.
5. Enter a name and submit it.

## Verification
- Successfully built and deployed both containers.
- Verified PostgreSQL database health.
- Tested the working Guestbook application.
- Verified database records using SQL.
- Confirmed data persistence after removing and recreating containers.

## Screenshots
Project execution screenshots are available in the screenshots folder.

## Learning Outcomes
Gained hands-on experience in Docker Compose, containerized application deployment, service communication, database integration, health checks and persistent storage.

## Note
This is an educational project using a Flask development server and demonstration database credentials, not a production deployment.
