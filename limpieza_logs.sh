
#!/bin/bash

echo "$(date) - Iniciando limpieza de logs..." >> /home/ubuntu/limpieza.log
sudo find /var/log -name "*.log" -mtime +7 -delete
echo "$(date) - Limpieza completada." >> /home/ubuntu/limpieza.log

