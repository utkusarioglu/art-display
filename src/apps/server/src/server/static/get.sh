#!/env/bin/bash

PYZ_FILE=art.pyz
SOURCE_URL="192.168.1.151:5000/app/pyz"
START_URL="localhost:5000"
# this is the filename /app/log expects
LOG_FILE="art.log"

function move_mouse {
  # This ensures that the mouse cursor is hidden in kiosk mode
  echo "Starting mouse move for every 10seconds"
  (
    flock -n 200 || exit 0

    while true; do
      sleep 10
      xdotool mousemove 1920 0
      sleep 1
      xdotool mousemove 1920 1080
    done
  ) 200>/tmp/move_mouse.lock
}


function start_app {
  start_mode=${1:="pull"}

  echo "Starting in mode $start_mode…"
  if [ "$start_mode" == "pull" ]; then
    echo "Pulling $SOURCE_URL to $PYZ_FILE"
    wget $SOURCE_URL -O $PYZ_FILE
  fi

  echo "Scheduling firefox kiosk for 5 at $START_URL…"
 #  bash -c "sleep 5; firefox --kiosk $START_URL" &

  echo "Starting server…"
  python3 $PYZ_FILE > $LOG_FILE
  exit_status=$?
  echo "Exited with $exit_status"
}

function main {
  # move_mouse &

  while [ true ]; do
    case $exit_status in
      41)
        echo "Pulling & Starting…"
        start_app pull
        ;;
      42)
        echo "Pulling & Restarting after 5…"
        sleep 5
        start_app pull
        ;;
      43)
        echo "Starting…"
        start_app start
        ;;
      44)
        echo "Restarting after 5…"
        sleep 5
        start_app start
        ;;
      60)
        # You need to do:
        # visudo
        # Then include
        # utkusarioglu ALL=(root) NOPASSWD: /usr/sbin/reboot, /usr/sbin/shutdown
        # For the reboots and such to work
        echo "Rebooting…"
        /usr/sbin/reboot
        exit 0;
        ;;
      61)
        echo "Shutting Down…"
        /usr/sbin/shutdown now
        exit 0
        ;;
      *)
        echo "Exiting."
        exit 0
    esac
  done
}

# Will pull the latest version. requires running server
exit_status=41
if [ "$1" == "start-only" ]; then
  # Will not pull, it will use the local file
  exit_status=43
fi

main
