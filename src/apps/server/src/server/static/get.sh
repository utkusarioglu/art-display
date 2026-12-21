#!/env/bin/bash

FILE=art.pyz
URL="192.168.1.151:5000/get/pyz"
START="localhost:5000"

echo "Pulling $URL to $FILE"
echo "Starting $START in firefox kiosk"
echo "Will interfere with mouse movements to ensure the mouse is hidden"

wget $URL -O $FILE

move_mouse() {
  while true; do
    sleep 10
    xdotool mousemove 1920 0
    sleep 1
    xdotool mousemove 1920 1080
  done
}

pkill -x firefox

move_mouse & 
bash -c "firefox --kiosk $START" &

python3 $FILE
