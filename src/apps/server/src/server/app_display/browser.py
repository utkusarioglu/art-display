import subprocess


import subprocess
import psutil


class Browser:
    def __init__(self):
        self.processes = []
        self.acquire()

    def acquire(self):
        self.processes = [
            psutil.Process(p.pid)
            for p in psutil.process_iter(["name"])
            if p.info["name"] and "firefox" in p.info["name"].lower()
        ]

    def running(self):
        return any(p.is_running() for p in self.processes)

    def start(self):
        if self.running():
            return

        self.processes = []

        subprocess.Popen(
            ["firefox", "--kiosk", "localhost:5000"], start_new_session=True
        )

        self.acquire()

    def stop(self):
        self.acquire()

        for process in self.processes:
            try:
                process.terminate()
            except psutil.NoSuchProcess:
                pass

        _, alive = psutil.wait_procs(self.processes, timeout=10)

        for process in alive:
            try:
                process.kill()
            except psutil.NoSuchProcess:
                pass

        self.processes = []

    def restart(self):
        self.stop()
        self.start()


browser = Browser()
