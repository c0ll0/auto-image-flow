import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from .utils.logger import log
from .processor import ImageProcessor

class ImageDropHandler(FileSystemEventHandler):
    """
    Listens for new image files dropped into a directory and processes them immediately.
    """
    def __init__(self, processor: ImageProcessor):
        self.processor = processor
        self.supported_formats = {'.jpg', '.jpeg', '.png', '.webp'}

    def on_created(self, event):
        if not event.is_directory:
            ext = os.path.splitext(event.src_path)[1].lower()
            if ext in self.supported_formats:
                log.info(f"New image detected: {event.src_path}")
                # We add a small sleep to ensure the file is completely written before processing
                time.sleep(1)
                self.processor.process_image(event.src_path)

class DirectoryWatcher:
    """
    Sets up the watchdog observer to monitor the target folder.
    """
    def __init__(self, input_dir: str, processor: ImageProcessor):
        self.input_dir = input_dir
        self.processor = processor
        self.observer = Observer()
        
        # Ensure directory exists
        os.makedirs(self.input_dir, exist_ok=True)

    def run(self):
        event_handler = ImageDropHandler(self.processor)
        self.observer.schedule(event_handler, self.input_dir, recursive=False)
        self.observer.start()
        
        log.info(f"👀 [bold cyan]Watching for new images in:[/bold cyan] {self.input_dir}")
        log.info("Press [bold red]Ctrl+C[/bold red] to stop.")
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            self.observer.stop()
            log.info("\nWatcher stopped peacefully. Have a nice day!")
        self.observer.join()
