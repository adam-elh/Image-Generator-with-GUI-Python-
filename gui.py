import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from PIL import Image, ImageTk

class ImageGeneratorGUI:
    def __init__(self, master, generate_callback):
        self.master = master
        self.generate_callback = generate_callback
        master.title("Stable Diffusion Image Generator")
        master.geometry("600x600")
        master.minsize(400, 400)

        # Prompt entry
        self.label = tk.Label(master, text="Loading model... Please wait.")
        self.label.pack(pady=5)

        self.prompt_entry = tk.Entry(master, width=50)
        self.prompt_entry.pack(pady=5)
        self.prompt_entry.config(state="disabled")

        # Generate button
        self.generate_button = tk.Button(master, text="Generate Image", command=self.generate_image)
        self.generate_button.pack(pady=10)
        self.generate_button.config(state="disabled")

        # Canvas to display image
        self.canvas = tk.Label(master, bg="gray")
        self.canvas.pack(fill=tk.BOTH, expand=True, pady=10, padx=10)

        # Progress bar
        self.progress = ttk.Progressbar(master, orient="horizontal", length=400, mode="determinate")
        self.progress.pack(pady=5)
        self.progress["value"] = 0

        # Keep reference to current image
        self.original_image = None
        self.tk_image = None

        # Bind window resize event
        master.bind("<Configure>", self.on_resize)

    def update_progress(self, value):
        self.progress["value"] = value
        self.master.update_idletasks()

    def model_loaded(self):
        """Enable GUI once model is loaded."""
        self.prompt_entry.config(state="normal")
        self.generate_button.config(state="normal")
        self.label.config(text="Enter a prompt:")
        self.progress.pack_forget()

    def generate_image(self):
        prompt = self.prompt_entry.get()
        if not prompt.strip():
            messagebox.showerror("Error", "Please enter a prompt.")
            return

        image = self.generate_callback(prompt)
        if image:
            self.original_image = image
            self.display_image()
        else:
            messagebox.showerror("Error", "Image generation failed.")

    def display_image(self):
        """Resize the image to fit the current canvas while keeping aspect ratio."""
        if self.original_image:
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()

            # Avoid zero dimensions during initialization
            if canvas_width <= 1 or canvas_height <= 1:
                self.master.after(100, self.display_image)
                return

            # Resize while maintaining aspect ratio
            resized_image = self.original_image.copy()
            resized_image.thumbnail((canvas_width, canvas_height))
            self.tk_image = ImageTk.PhotoImage(resized_image)
            self.canvas.config(image=self.tk_image)

    def on_resize(self, event):
        """Called when window is resized."""
        self.display_image()
