import sounddevice as sd
import numpy as np
import queue
import threading
import wave
from faster_whisper import WhisperModel
from deep_translator import GoogleTranslator

print("THIS AI MODULE WORKS USING THE PRINCIPE OF RECORDING ONLY 5 SECONDS OF SENTENCE")

samplerate = 16000
blocksize = 4000
channels = 1
dtype = "int16"
q = queue.Queue()

model = WhisperModel("tiny", compute_type="int8")
target_lang = str(input("language: "))  

def callback(indata, frames, time, status):
    q.put(indata.copy())

def audio_stream():
    with sd.InputStream(callback=callback,
                        channels=channels,
                        samplerate=samplerate,
                        blocksize=blocksize,
                        dtype=dtype):
        print("----SPEAK----")
        while True:
            sd.sleep(100)

def recognizer_loop():
    buffer = np.empty((0,), dtype=np.int16)
    seconds_per_chunk = 5
    chunk_samples = samplerate * seconds_per_chunk

    while True:
        while not q.empty():
            data = q.get()
            data = np.frombuffer(data, dtype=np.int16)
            buffer = np.concatenate((buffer, data))

            if len(buffer) >= chunk_samples:
                audio_chunk = buffer[:chunk_samples]
                buffer = buffer[chunk_samples:]

                filename = "temp.wav"
                with wave.open(filename, "wb") as wf:
                    wf.setnchannels(1)
                    wf.setsampwidth(2)
                    wf.setframerate(samplerate)
                    wf.writeframes(audio_chunk.tobytes())

                segments, info = model.transcribe(filename)
                print(f"Language: {info.language}")

                for seg in segments:
                    original_text = seg.text.strip()
                    print(f"[{seg.start:.1f} - {seg.end:.1f}] {original_text}")

                    if original_text:
                        translated = GoogleTranslator(source='auto', target=target_lang).translate(original_text)
                        print(f"Translated: {translated}")
                print()

threading.Thread(target=audio_stream, daemon=True).start()
recognizer_loop()