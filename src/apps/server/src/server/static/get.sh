#!/env/bin/bash

FILE=art.pyz
URL="192.168.1.151:5000/app/pyz"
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

echo "Killing firefox kiosk…"
pkill -SIGTERM -f firefox
# echo "Sleeping for 10"

# move_mouse & 
echo "Scheduling firefox kiosk for 20…"
bash -c "sleep 20; firefox --kiosk $START" &

echo "Killing server…"
pkill -SIGINT -f "python3 $FILE"
sleep 10
echo "Starting server…"
python3 $FILE
