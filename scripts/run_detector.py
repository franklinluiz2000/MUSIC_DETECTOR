import os
import pickle
from tqdm import tqdm
from importlib_metadata import files
from app import config
from app.audio_processing import extract_audio
from app.embedding import generate_embedding
from app.detector import detect_segments
from app.post_processing import group_results
from app.report import generate_report

def load_fingerprints():
    if os.path.exists("models/fingerprints.pkl"):
        with open("models/fingerprints.pkl", "rb") as f:
            return pickle.load(f)

    fingerprints = {}

    files = os.listdir(config.REFERENCE_PATH)

    for file in tqdm(files, desc="Gerando fingerprints"):
        path = os.path.join(config.REFERENCE_PATH, file)

        audio, sr = extract_audio(path)
        emb = generate_embedding(audio, sr)

        fingerprints[file] = emb

    os.makedirs("models", exist_ok=True)

    with open("models/fingerprints.pkl", "wb") as f:
        pickle.dump(fingerprints, f)

    return fingerprints


def main():
    print("Carregando fingerprints...")
    fingerprints = load_fingerprints()

    print("Processando vídeo...")
    audio, sr = extract_audio(config.VIDEO_PATH)

    results = detect_segments(audio, sr, fingerprints, config)

    grouped = group_results(results)

    generate_report(grouped, config.OUTPUT_PATH)


if __name__ == "__main__":
    main()