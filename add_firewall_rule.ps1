#Requires -RunAsAdministrator

netsh advfirewall firewall add rule name="Django Dev Server" dir=in action=allow protocol=TCP localport=8000

Write-Host "Firewall rule added successfully. The Django app should now be accessible from other devices."
