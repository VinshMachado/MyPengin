import subprocess

def Speak(text):
    process = subprocess.Popen(
        [
            "piper",
            "--model", "./voices/en_US-amy-medium.onnx",
            "--output_raw"
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL
    )

    audio, _ = process.communicate(input=text.encode("utf-8"))

    subprocess.run(
        ["aplay", "-r", "22050", "-f", "S16_LE", "-t", "raw", "-c", "1"],
        input=audio,
        check=True
    )



