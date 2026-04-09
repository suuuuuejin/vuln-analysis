#!/bin/sh
export APP_ENV=dev
export JWT_SECRET=debug-secret
python3 api/app.py
