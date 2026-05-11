#!/bin/bash

echo "=== Inicio de tareas repetitivas ==="

echo "Limpiando archivos temporales..."
sudo rm -rf /tmp/*

echo "Uso del disco:"
df -h

echo "Uso de memoria:"
free -h

echo "=== Tareas completadas ==="

