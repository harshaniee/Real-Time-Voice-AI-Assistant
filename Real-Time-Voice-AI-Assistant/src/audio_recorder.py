import sounddevice as sd
import soundfile as sf

sample_rate = 16000
duration = 5
channels = 1

print("Recording started...")
print("Speak for 5 seconds.")

recording = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=channels,
    dtype="float32"
)

sd.wait()

sf.write("audio/test_recording.wav", recording, sample_rate)

print("Recording completed!")
print("Audio saved successfully.")