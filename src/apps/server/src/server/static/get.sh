#!/env/bin/bash

move_mouse() {
  while true; do
    sleep 10
    xdotool mousemove 1920 0
    sleep 1
    xdotool mousemove 1920 1080
  done
}

FILE=art.pyz
URL="192.168.1.151:5000/app/pyz"
START="localhost:5000"

exit_status=42

mouse_move &

while [ $exit_status -eq 42 ]; do
  echo "Pulling $URL to $FILE"
  echo "Starting $START in firefox kiosk"
  echo "Will interfere with mouse movements to ensure the mouse is hidden"

  wget $URL -O $FILE

  echo "Scheduling firefox kiosk for 20…"
  bash -c "sleep 5; firefox --kiosk $START" &

  echo "Starting server…"
  python3 $FILE
  exit_status=$?
  echo "Sleeping for 5…"
  sleep 5
done
