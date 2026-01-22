# RunPod AudioLDM2 Serverless

A serverless RunPod endpoint for generating audio from text prompts using [AudioLDM2](https://github.com/haoheliu/AudioLDM2).

## Features

- **Text-to-Audio**: Generate sound effects, music, and ambient sounds from text descriptions.
- **Serverless**: Scales to zero when not in use, spins up on demand.
- **API Ready**: Standard RunPod `/run` and `/status` endpoints.

## API Usage

### Input

```json
{
  "input": {
    "prompt": "Car engine rumbling with wind noise",
    "duration": 10,
    "steps": 20,
    "negative_prompt": "Low quality, distorted",
    "seed": 42
  }
}
```

### Output

```json
{
  "audio_base64": "BASE64_ENCODED_WAV",
  "format": "wav",
  "sample_rate": 16000
}
```

## Deployment

1. Push this repo to GitHub.
2. GitHub Actions will automatically build and push the Docker image to GHCR.
3. On RunPod, create a new Template with:
   - Image: `ghcr.io/YOUR_USER/runpod-audioldm2:main`
   - Container Disk: 20GB+ recommended
   - GPU: Any NVIDIA GPU with 8GB+ VRAM
4. Create a Serverless Endpoint from the Template.

## Local Development (Optional)

```bash
docker build -t audioldm2 .
docker run --gpus all -p 8000:8000 audioldm2
```
