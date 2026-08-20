@echo off
title CineMatch AI

timeout /t 3 > nul
start http://localhost:8501

streamlit run app.py