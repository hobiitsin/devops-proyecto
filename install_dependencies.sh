#!/bin/bash

echo "Actualizando sistema..."
sudo apt update -y

echo "Instalando dependencias..."
sudo apt install -y git vim docker.io python3 python3-pip

echo "Listo, todas las dependencias instaladas."
