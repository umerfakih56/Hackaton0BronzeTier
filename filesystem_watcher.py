import sys
import time
import logging
from watchdog.observers import Observer
from watchdog.events import LoggingEventHandler

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,
                        format='%(asctime)s - %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S')
    
    # Needs_Action folder ko watch karega
    path = sys.argv[1] if len(sys.argv) > 1 else 'Needs_Action'
    
    event_handler = LoggingEventHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()
    
    print(f"Watcher started on folder: {path}")
    print("New or modified files ka log yahan dikhega. Ctrl+C se band karo.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("Watcher band ho gaya.")
    observer.join()