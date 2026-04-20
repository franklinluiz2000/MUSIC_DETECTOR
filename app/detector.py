import numpy as np
from tqdm import tqdm
from sklearn.metrics.pairwise import cosine_similarity

def cosine_sim(a, b):
    return cosine_similarity([a], [b])[0][0]

def detect_segments(audio, sr, fingerprints, config):
    results = []

    duration = len(audio) / sr

    steps = np.arange(0, duration, config.STEP)

    for start in tqdm(steps, desc="Processando vídeo", unit="segmento"):
        end = start + config.WINDOW_SECONDS

        segment = audio[int(start*sr):int(end*sr)]
        if len(segment) < sr:
            continue

        from app.embedding import generate_embedding
        seg_emb = generate_embedding(segment, sr)

        for name, ref_emb in fingerprints.items():
            tqdm.write(f"Comparando com: {name}")
            sim = cosine_sim(seg_emb, ref_emb)

            if sim >= config.THRESHOLD:
                results.append({
                    "trilha": name,
                    "inicio": round(start, 2),
                    "fim": round(end, 2),
                    "similaridade": round(sim, 3)
                })

    return results