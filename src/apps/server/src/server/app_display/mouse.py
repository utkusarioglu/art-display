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
                    while true; do
                        sleep 10
                        xdotool mousemove 1920 0
                        sleep 1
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
            subprocess.run(["pkill", "-TERM", "-P", str(pid)])
            subprocess.run(["kill", "-TERM", str(pid)])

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
