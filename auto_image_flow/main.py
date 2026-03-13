import argparse
import sys
from .utils.logger import log
from .processor import ImageProcessor
from .watcher import DirectoryWatcher

def main():
    parser = argparse.ArgumentParser(description="AutoImageFlow - E-Commerce Image Optimizer CLI")
    parser.add_argument(
        "--input", 
        type=str, 
        default="input_images", 
        help="Directory to watch for new images"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default="output_images", 
        help="Directory to save the optimized images"
    )
    
    args = parser.parse_args()

    # Welcome Banner using Rich logic handled inside logger implicitly
    log.info("\n[bold magenta]🚀 Starting Auto Image Flow...[/bold magenta]")
    log.info("An automated pipeline to optimize E-commerce images on the fly.\n")
    
    processor = ImageProcessor(output_dir=args.output)
    
    try:
        watcher = DirectoryWatcher(input_dir=args.input, processor=processor)
        watcher.run()
    except Exception as e:
        log.error(f"Fatal error running application: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
