import openl3
import numpy as np

def generate_embedding(audio, sr):
    emb, _ = openl3.get_audio_embedding(
        audio,
        sr,
        content_type="music",
        embedding_size=512
    )
    return np.mean(emb, axis=0)