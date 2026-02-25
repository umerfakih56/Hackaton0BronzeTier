import sys
import time
import logging
import os
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Logging setup - Logs folder mein bhi save hoga
LOG_FILE = os.path.join("Logs", "agent_activity.log")
os.makedirs("Logs", exist_ok=True)

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S',
                    handlers=[
                        logging.FileHandler(LOG_FILE),
                        logging.StreamHandler()
                    ])

class AgentActionHandler(FileSystemEventHandler):
    """Handbook Rules ke mutabiq actions perform karne wala handler"""
    
    def on_created(self, event):
        if not event.is_directory:
            filename = os.path.basename(event.src_path)
            logging.info(f"📂 Nayi file detect hui: {filename}")
            
            # Rule: Har action ko log karo
            self.process_file(event.src_path, filename)

    def process_file(self, file_path, filename):
        print(f"🤖 Agent is processing: {filename}...")
        
        # Thoda delay taake lage AI kaam kar raha hai
        time.sleep(2)
        
        # Rule: Kaam khatam hone ke baad file ko /Done/ mein move kar do
        done_path = os.path.join("Done", filename)
        
        try:
            # Ensure Done folder exists
            os.makedirs("Done", exist_ok=True)
            
            # File Move karna
            shutil.move(file_path, done_path)
            logging.info(f"✅ Success: {filename} moved to /Done/ folder.")
            print(f"✔️ Task Complete: {filename} is now in Done folder.")
        except Exception as e:
            logging.error(f"❌ Error moving file: {e}")

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else 'Needs_Action'
    
    # Ensure monitoring path exists
    os.makedirs(path, exist_ok=True)
    
    event_handler = AgentActionHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    observer.start()
    
    print(f"🛡️ Bronze Agent Watcher started on: {path}")
    print("📢 Rule: Files moving from Needs_Action -> Done")
    print("Press Ctrl+C to stop.")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\n👋 Watcher band ho gaya.")
    observer.join()