import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

VOICE_DIR = os.path.join(BASE_DIR, "src", "voices", "en_US", "arctic_voice")

INPUT_DIR = os.path.join(BASE_DIR, "src", "input")

OUTPUT_DIR = os.path.join(BASE_DIR, "src", "output")


def convert_text_to_speech(text, output_file, voice):
    print("Converting text to speech...")

    echo_process = subprocess.Popen(["echo", text], stdout=subprocess.PIPE, text=True)

    piper_process = subprocess.Popen(
        [
            "piper",
            "--model",
            voice,
            "--output_file",
            f"{output_file}.wav",
        ],
        stdin=echo_process.stdout,
        stdout=subprocess.PIPE,
        text=True,
    )

    _, error = piper_process.communicate()

    if error:
        print("Error during conversion:", error)
    else:
        print(f"Conversion completed. Output file: {output_file}.wav")


def main():
    print("BASE_DIR:", BASE_DIR)
    print("VOICE_DIR:", VOICE_DIR)
    print("INPUT_DIR:", INPUT_DIR)

    output_file = os.path.join(OUTPUT_DIR, "output_audio")

    # content = "Olá, este é um teste de conversão de texto para fala usando o modelo Cadu."

    voice = os.path.join(VOICE_DIR, "en_US-arctic-medium.onnx")

    with open(os.path.join(INPUT_DIR, "input.txt"), "r", encoding="utf-8") as file:
        content = file.read()

    convert_text_to_speech(content, output_file, voice)


if __name__ == "__main__":
    main()
