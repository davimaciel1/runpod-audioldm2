
# Base image with Python 3.10 and PyTorch 2.1 (CUDA 11.8)
FROM pytorch/pytorch:2.1.0-cuda11.8-cudnn8-runtime

# Install system dependencies (ffmpeg is crucial for audio)
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
# runpod: The SDK
# diffusers, transformers, accelerate: For the model
# scipy: For audio processing
RUN pip install --no-cache-dir \
    runpod \
    scipy \
    diffusers==0.24.0 \
    transformers \
    accelerate \
    audioldm2

# Cache the model during build to speed up cold starts
# We create a small script to download the model into the image
COPY builder.py /builder.py
RUN python /builder.py && rm /builder.py

# Add handler
COPY handler.py /handler.py

# Command to run the handler
CMD [ "python", "-u", "/handler.py" ]
