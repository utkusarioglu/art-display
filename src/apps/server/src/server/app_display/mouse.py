import os
import signal
import subprocess
from app_logger import logger


class MouseController:
    LOCK_FILE = "/tmp/mouse-controller.pid"

    def start(self):
        if self._find_process():
            return

        logger.info("mouse move enabled")

        process = subprocess.Popen(
            [
                "bash",
                "-c",
                """
                echo $$ > /tmp/mouse-controller.pid
                trap 'rm -f /tmp/mouse-controller.pid; exit 0' TERM
                while true; do
                    sleep 10
                    xdotool mousemove 1920 0
                    sleep 1
                    xdotool mousemove 1920 1080
                done
                """,
            ],
            start_new_session=True,
        )

    def stop(self):
        logger.info("mouse move disabled")

        pid = self._find_process()

        if pid:
            try:
                os.killpg(pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

        subprocess.run(["xdotool", "mousemove", "100", "100"])

    def _find_process(self):
        try:
            with open(self.LOCK_FILE) as f:
                pid = int(f.read().strip())

            os.kill(pid, 0)
            return pid
        except (FileNotFoundError, ValueError, ProcessLookupError):
            return None


mouse = MouseController()
