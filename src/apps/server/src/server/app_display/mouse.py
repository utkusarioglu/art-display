import subprocess

import os
import signal
import subprocess


class MouseController:
    PROCESS_NAME = "mouse-controller"

    def start(self):
        if self._find_process():
            return

        print("start mouse enabled")

        subprocess.Popen(
            [
                "bash",
                "-c",
                f"""
                exec -a {self.PROCESS_NAME} bash -c '
                    trap "exit 0" TERM INT
                    while true; do
                        sleep 10 &
                        wait $!
                        xdotool mousemove 1920 0
                        sleep 1 &
                        wait $!
                        xdotool mousemove 1920 1080
                    done
                '
                """,
            ],
            start_new_session=True,
        )

    def stop(self):
        print("mouse move disabled")

        pid = self._find_process()

        if pid:
            os.killpg(pid, signal.SIGTERM)

        subprocess.run(["xdotool", "mousemove", "100", "100"])

    def _find_process(self):
        result = subprocess.run(
            ["pgrep", "-f", f"^{self.PROCESS_NAME}$"],
            capture_output=True,
            text=True,
        )

        if result.stdout.strip():
            return int(result.stdout.strip().splitlines()[0])

        return None


mouse = MouseController()
