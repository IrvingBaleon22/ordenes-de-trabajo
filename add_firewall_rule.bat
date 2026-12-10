@echo off
netsh advfirewall firewall add rule name="Django Dev Server" dir=in action=allow protocol=TCP localport=8000
echo Firewall rule added. Press any key to exit.
pause > nul
