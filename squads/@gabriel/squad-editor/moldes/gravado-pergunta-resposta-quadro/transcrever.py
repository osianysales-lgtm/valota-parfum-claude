import json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8")
P = "Club de Nuit Elite, Pacific Aura, Bidaya Vanilla, Club de Nuit Parfum, Asad Elixir, Hawas Terra, Supremacy Collector's Edition, Club de Nuit Sillage, Maahir Honor, Club de Nuit Iconic, Khamrah Qahwa, The Kingdom, Fakhar Black, Club de Nuit Oud, horas, fixação, Valota Parfum, grupo, link na bio."
for i in [1, 2]:
    w = wave.open(f"audio/c{i}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, initial_prompt=P, vad_filter=False)
    out = []
    for s in segs:
        print(f"[{i}] {s.start:6.2f}-{s.end:6.2f} {s.text}")
        out += [{"w": x.word.strip(), "s": round(x.start, 2), "e": round(x.end, 2)} for x in s.words]
    json.dump(out, open(f"audio/c{i}.json", "w"), ensure_ascii=False)
