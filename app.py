from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from faster_whisper import WhisperModel
import tempfile, os

app = FastAPI(title="PITA Karaoke AI")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
_model = None

@app.get("/health")
def health():
    return {"status":"ok","service":"PITA Karaoke AI"}

@app.post("/api/transcribe")
async def transcribe(file: UploadFile = File(...)):
    global _model
    suffix = os.path.splitext(file.filename or "audio.mp3")[1] or ".mp3"
    path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(await file.read())
            path = tmp.name
        if _model is None:
            _model = WhisperModel(os.getenv("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
        segments, info = _model.transcribe(path, language="vi", word_timestamps=True, vad_filter=True)
        result = []
        for seg in segments:
            # Sentence-level timestamps; user can refine each line in the editor.
            result.append({"start": round(seg.start, 2), "end": round(seg.end, 2), "text": seg.text.strip()})
        return {"language": info.language, "segments": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if path and os.path.exists(path):
            os.remove(path)
