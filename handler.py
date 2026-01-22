
import runpod
import torch
from diffusers import AudioLDM2Pipeline
import scipy
import base64
import io
import numpy as np

# --- Warm Start: Load Model Globaly ---
print("Loading AudioLDM2 Pipeline...")
device = "cuda" if torch.cuda.is_available() else "cpu"
model_id = "haoheliu/AudioLDM2"

# Load pipeline (it should be cached from builder.py)
pipe = AudioLDM2Pipeline.from_pretrained(model_id, torch_dtype=torch.float16)
pipe = pipe.to(device)
print("Pipeline loaded successfully.")

def handler(job):
    """ Handler function that will be used to process jobs. """
    job_input = job['input']
    
    # 1. Parse Input
    prompt = job_input.get('prompt')
    negative_prompt = job_input.get('negative_prompt', 'Low quality')
    duration = job_input.get('duration', 10) # Seconds
    num_inference_steps = job_input.get('steps', 20)
    
    if not prompt:
        return {"error": "Missing 'prompt' in input"}

    print(f"Generating audio for prompt: {prompt}")

    # 2. Inference
    # The pipeline returns an AudioPipelineOutput
    # 'audios' is a list of numpy arrays
    generator = torch.Generator(device).manual_seed(job_input.get('seed', 42))
    audio_output = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=num_inference_steps,
        audio_length_in_s=duration,
        generator=generator
    ).audios[0]

    # 3. Process Output (Numpy -> Wav Bytes -> Base64)
    # AudioLDM2 usually outputs 16kHz audio
    sample_rate = 16000 
    
    # Normalize if needed (usually already -1 to 1)
    # Convert to 16-bit PCM
    audio_int16 = (audio_output * 32767).astype(np.int16)
    
    virtual_file = io.BytesIO()
    scipy.io.wavfile.write(virtual_file, rate=sample_rate, data=audio_int16)
    
    encoded_audio = base64.b64encode(virtual_file.getvalue()).decode('utf-8')

    # 4. Return
    return {
        "audio_base64": encoded_audio,
        "format": "wav",
        "sample_rate": sample_rate
    }

# Start the handler
runpod.serverless.start({"handler": handler})
