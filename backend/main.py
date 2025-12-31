from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import subprocess

app = FastAPI()

# ✅ CORS (fixes Axios Network Error)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "project": "Simran’s Live DevOps Playground",
        "author": "Simran Anand",
        "status": "Backend Running"
    }

@app.get("/health")
def health():
    return {"health": "OK"}

CONTAINER_NAME = "playground-nginx"

@app.post("/docker/start")
def start_container():
    subprocess.run(
        ["docker", "rm", "-f", CONTAINER_NAME],
        capture_output=True
    )

    result = subprocess.run(
        ["docker", "run", "-d", "--name", CONTAINER_NAME, "nginx"],
        capture_output=True,
        text=True
    )

    return {
        "message": "Container started",
        "container_id": result.stdout.strip()
    }

@app.post("/docker/stop")
def stop_container():
    result = subprocess.run(
        ["docker", "stop", CONTAINER_NAME],
        capture_output=True,
        text=True
    )
    return {"message": result.stdout.strip() or "Container stopped"}

@app.get("/docker/logs")
def docker_logs():
    result = subprocess.run(
        ["docker", "logs", "--tail", "30", CONTAINER_NAME],
        capture_output=True,
        text=True
    )
    return {"logs": result.stdout}

@app.get("/docker/status")
def docker_status():
    result = subprocess.run(
        ["docker", "ps", "-q", "-f", f"name={CONTAINER_NAME}"],
        capture_output=True,
        text=True
    )

    if result.stdout.strip():
        return {"status": "RUNNING"}

    return {"status": "STOPPED"}
