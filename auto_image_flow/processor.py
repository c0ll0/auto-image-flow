import os
from pathlib import Path
from PIL import Image, ImageOps
from rembg import remove
from .utils.logger import log

class ImageProcessor:
    def __init__(self, output_dir: str):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        # Assuming we want a standard 1080x1080 square for e-commerce
        self.target_size = (1080, 1080)

    def process_image(self, input_path: str):
        """
        Processes a single image:
        1. Removes Background
        2. Resizes and pads to a perfect square
        3. Saves as an optimized WebP
        """
        input_file = Path(input_path)
        log.info(f"Processing started: [blue]{input_file.name}[/blue]")

        try:
            # 1. Open Image & Remove Background
            original_image = Image.open(input_file)
            log.info("Removing background with AI...")
            image_no_bg = remove(original_image)

            # 2. Add White Background (for E-commerce standard)
            # Create a white canvas
            white_canvas = Image.new("RGB", image_no_bg.size, (255, 255, 255))
            # Paste the cutout using its alpha channel as a mask
            white_canvas.paste(image_no_bg, mask=image_no_bg.split()[3])

            # 3. Resize and Pad to Square
            log.info(f"Squaring and resizing to {self.target_size}...")
            # This maintains aspect ratio and pads the rest with white
            final_image = ImageOps.pad(white_canvas, self.target_size, color=(255, 255, 255))

            # 4. Save as Optimized WebP
            output_filename = f"{input_file.stem}_optimized.webp"
            output_path = self.output_dir / output_filename
            
            final_image.save(output_path, "WEBP", quality=85)
            log.info(f"[green]Success![/green] Saved optimized image to {output_filename}")

        except Exception as e:
            log.error(f"[red]Failed to process {input_file.name}: {str(e)}[/red]")
