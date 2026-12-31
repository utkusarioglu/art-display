#!/env/bin/bash

EXEC_FILE=./art
SOURCE_URL="192.168.1.151:5000/install/app"
START_URL="localhost:5000"

function start_app {
  start_mode=${1:="update"}

  echo "Starting in mode $start_mode…"
  if [ "$start_mode" == "update" ]; then
    echo "Pulling $SOURCE_URL to $EXEC_FILE"
    wget $SOURCE_URL -O $EXEC_FILE
  fi

  echo "Starting server…"
  chmod +x $EXEC_FILE
  $EXEC_FILE
  exit_status=$?
  echo "Exited with $exit_status"
}

function main {
  while [ true ]; do
    case $exit_status in
      41)
        echo "Pulling & Starting…"
        start_app update
        ;;
      42)
        echo "Updating & Restarting after 5…"
        sleep 5
        start_app update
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

# Will update the latest version. requires running server
exit_status=41
if [ "$1" == "start-only" ]; then
  # Will not update, it will use the local file
  exit_status=43
fi

main
