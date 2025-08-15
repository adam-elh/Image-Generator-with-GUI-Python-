import torch
from diffusers import StableDiffusionPipeline
import gui
import tkinter as tk
import threading
import time

pipe = None  # global pipeline

def load_model(progress_callback=None, finished_callback=None):
    """Load the Stable Diffusion model and update progress bar."""
    global pipe
    device = "cuda" if torch.cuda.is_available() else "cpu"

    # Simulate progress for download
    for i in range(0, 90, 10):
        if progress_callback:
            progress_callback(i)
        time.sleep(0.3)

    # Load actual model
    pipe = StableDiffusionPipeline.from_pretrained(
        "runwayml/stable-diffusion-v1-5",
        torch_dtype=torch.float16 if device == "cuda" else torch.float32
    )
    pipe = pipe.to(device)

    if progress_callback:
        progress_callback(100)
    if finished_callback:
        finished_callback()

def generate_image(prompt):
    """Generate image using the loaded pipeline."""
    global pipe
    if pipe is None:
        print("Model not loaded yet.")
        return None
    try:
        result = pipe(prompt, guidance_scale=7.5)
        return result.images[0]
    except Exception as e:
        print("Error generating image:", e)
        return None

# Setup GUI
root = tk.Tk()
app = gui.ImageGeneratorGUI(root, generate_image)

# Load model in background thread
threading.Thread(
    target=load_model,
    args=(app.update_progress, app.model_loaded),
    daemon=True
).start()

root.mainloop()