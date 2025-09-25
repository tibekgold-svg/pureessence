#!/bin/bash
echo "🚀 Starting Autobot Whiterock..."

cd "$(dirname "$0")"

pip install --upgrade pip
pip install -r requirements.txt

python main.py
