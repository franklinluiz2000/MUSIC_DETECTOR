import librosa

def extract_audio(path, sr=48000):
    audio, sr = librosa.load(path, sr=sr, mono=True)
    return audio, sr