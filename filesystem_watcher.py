import sys
import time
import logging
from watchdog.observers import Observer
from watchdog.events import LoggingEventHandler  # Yeh sahi hai – latest mein available

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S')
    
    # Path set karo – Needs_Action folder ya current
    path = sys.argv[1] if len(sys.argv) > 1 else 'Needs_Action'
    
    event_handler = LoggingEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()
    
    print(f"Watcher started on folder: {path}")
    print("Changes dekh raha hoon... New .md file banao test ke liye.")
    print("Band karne ke liye Ctrl+C daba do.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("Watcher stopped.")
    observer.join()