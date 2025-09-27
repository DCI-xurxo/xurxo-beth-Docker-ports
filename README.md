# Simple containerized Python web server — Port mapping demo

## What this example does
- Runs a minimal Python HTTP server inside a Docker container, listening on port **5000**.  
- Maps the container port **5000** to a host port (e.g., **8080**) so it can be accessed from a browser or via `curl`.

## Project files
- `server.py` — minimal Python server (binds to 0.0.0.0:5000).  
- `Dockerfile` — defines how to build the Docker image.

## Build the Docker image
```bash
docker build -t simple-web:1.0 .