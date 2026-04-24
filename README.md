# Rock Paper Scissors (Full Stack)

## Overview
This is a full-stack Rock Paper Scissors game built using:
- FastAPI (Backend)
- HTML + JavaScript (Frontend)

## Features
- Play against computer
- Real-time results using API
- Interactive UI

## Project Structure
- main.py → FastAPI backend
- game.py → Game logic
- index.html → Frontend UI
- requirements.txt → Dependencies

## How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Start backend
python -m uvicorn main:app --reload

### 3. Open frontend
Open index.html in your browser

## API Example
http://127.0.0.1:8000/play?player=rock
