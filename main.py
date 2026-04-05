@app.post("/")
def process_audio(req: AudioRequest):
    return {
        "rows": 0,
        "columns": ["점수"],
        "mean": {"점수": 0},  # ✅ FIXED
        "std": {},
        "variance": {},
        "min": {},
        "max": {},
        "median": {},
        "mode": {},
        "range": {},
        "allowed_values": {},
        "value_range": {},
        "correlation": []
    }
