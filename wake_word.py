import os
import pvporcupine
import pyaudio
import struct
from dotenv import load_dotenv

load_dotenv()

def wait_for_wake_word(keyword="hey ellis"):
    access_key = os.getenv("PICOVOICE_ACCESS_KEY")
    porcupine = pvporcupine.create(access_key=access_key, keywords=["bumblebee"])

    pa = pyaudio.PyAudio()

    audio_stream = pa.open(
        rate=porcupine.sample_rate,
        channels=1,
        format=pyaudio.paInt16,
        input=True,
        frames_per_buffer=porcupine.frame_length
    )

    print("Listening for wake word...")

    try:
        while True:
            pcm = audio_stream.read(porcupine.frame_length)
            pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)

            result = porcupine.process(pcm)

            if result >= 0:
                print("Wake word detected!")
                return True
    finally:
        audio_stream.close()
        pa.terminate()
        porcupine.delete()