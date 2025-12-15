import os
import subprocess

os.makedirs("/app/input", exist_ok=True)
os.makedirs("/app/output", exist_ok=True)

def process(input_file_id: str) -> str:
    result = subprocess.run(["solve-field", f"/app/input/{input_file_id}.png", "--dir", "/app/output", "--overwrite"], text=True)
    # print("RESULT IS ", result.stdout, "ERORR IS ", result.stderr)
    output_file_path = f"/app/output/{input_file_id}-ngc.png"
    asdf = subprocess.run(["ls", "."], capture_output=True, text=True)
    print("currentfolder", asdf.stdout)
    asdf = subprocess.run(["ls", "input"], capture_output=True, text=True)
    print("inputfolder", asdf.stdout)
    asdf = subprocess.run(["ls", "output"], capture_output=True, text=True)
    print("outputfolder", asdf.stdout)
    return output_file_path

