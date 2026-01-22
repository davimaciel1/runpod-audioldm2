
# builder.py
import torch
from diffusers import AudioLDM2Pipeline

def download_model():
    print("Downloading AudioLDM2 model...")
    model_id = "haoheliu/AudioLDM2"
    # Download and cache into the default Hugging Face cache directory
    pipe = AudioLDM2Pipeline.from_pretrained(model_id, torch_dtype=torch.float16)
    print("Model downloaded successfully.")

if __name__ == "__main__":
    download_model()
