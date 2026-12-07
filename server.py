import os
import subprocess
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"status": "ok", "message": "Worker yt-dlp ClipAI Activo"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/download")
def download_video(req: VideoRequest):
    try:
        output_file = "/tmp/video.mp4"
        if os.path.exists(output_file):
            os.remove(output_file)
        cmd = ["yt-dlp", "-f", "best[ext=mp4]/best", "-o", output_file, req.url]
        subprocess.run(cmd, check=True)
        return {"status": "success", "file": output_file}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
