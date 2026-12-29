import subprocess


class MouseController:
    PROCESS_NAME = "mouse-controller"

    def start(self):
        if self._find_process():
            return
        print("start mouse")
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
        print("stop mouse")
        pid = self._find_process()

        if pid:
            subprocess.run(["kill", str(pid)])

    def _find_process(self):
        result = subprocess.run(
            ["pgrep", "-f", f"^{self.PROCESS_NAME}$"], capture_output=True, text=True
        )

        if result.stdout.strip():
            return int(result.stdout.strip().splitlines()[0])

        return None


mouse = MouseController()
