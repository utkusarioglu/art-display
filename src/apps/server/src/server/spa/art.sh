#!/env/bin/bash

FILE=art.pyz
URL="192.168.1.151:5000/get/pyz"
START="localhost:5000"

echo "Pulling $URL to $FILE"
echo "Starting $START in firefox kiosk"

wget $URL -O $FILE

xdotool mousemove 1920 1080
pkill -x firefox

bash -c "firefox --kiosk $START" &
python3 $FILE
