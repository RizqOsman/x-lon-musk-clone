#!/bin/bash

# Script untuk menjalankan website yang sudah di-clone
# Memeriksa apakah Node.js terinstall
if command -v node &> /dev/null
then
    echo "Node.js terdeteksi, menggunakan npm start..."
    npm install
    npm start
else
    echo "Node.js tidak ditemukan, menggunakan Python server..."
    
    # Membuat direktori untuk log file
    LOG_DIR="logs"
    mkdir -p "$LOG_DIR"
    
    # Menjalankan API server di background
    echo "Menjalankan API server di port 8001..."
    cd admin
    python api.py 8001 > "../$LOG_DIR/api.log" 2>&1 &
    API_PID=$!
    cd ..
    
    # Memberi waktu untuk API server mulai
    sleep 2
    
    # Menjalankan web server
    echo "Menjalankan web server di port 8000..."
    echo "Website dapat diakses di: http://localhost:8000"
    echo "Admin panel di: http://localhost:8000/admin"
    echo "Tekan Ctrl+C untuk menghentikan server"
    
    # Menangani interrupt signal untuk menghentikan proses background
    trap "kill $API_PID 2> /dev/null; exit" INT TERM
    
    python -m http.server 8000
    
    # Menghentikan API server ketika web server dihentikan
    kill $API_PID 2> /dev/null
fi
