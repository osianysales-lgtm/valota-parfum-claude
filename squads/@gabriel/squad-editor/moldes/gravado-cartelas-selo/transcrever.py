import sys, json, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8")
for i in [1,2,3,4]:
    w = wave.open(f"output/v100-lattafa/audio/l{i}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768
    segs, _ = m.transcribe(a, language="pt", word_timestamps=True, initial_prompt="Lattafa Dynasty, perfume, dupe, hypado, Mercado Livre, loja oficial, grupo, link da bio, vale o frasco.")
    out = []
    for s in segs:
        print(f"[{i}] {s.start:6.2f}-{s.end:6.2f} {s.text}")
        out += [{"w": x.word.strip(), "s": round(x.start,2), "e": round(x.end,2)} for x in s.words]
    json.dump(out, open(f"output/v100-lattafa/audio/l{i}.json","w"), ensure_ascii=False)
