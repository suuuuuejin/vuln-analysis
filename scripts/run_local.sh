#!/bin/sh
node web/server.js &
python3 api/app.py
