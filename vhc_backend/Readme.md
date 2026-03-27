# Virtual Health Companion (VHC) – Backend

The Virtual Health Companion (VHC) backend is a Flask-based server designed to support a prototype health monitoring system. It processes user-provided and simulated health data and provides API endpoints for storing, analysing, and retrieving health-related information.

---

## Overview

This backend component is responsible for handling application logic, managing user data, and generating basic insights based on health metrics such as step count, heart rate, sleep duration, hydration, and stress indicators.

The system is developed as part of an academic coursework project and focuses on demonstrating system design, API development, and data handling rather than real medical accuracy.

---

## Features

- User authentication (signup/login with secure password handling)  
- Storage and processing of health-related data:
  - Step count  
  - Heart rate  
  - Sleep duration  
  - Water intake  
- Manual and text-based input processing (basic NLP)  
- Stress estimation based on user input and health indicators  
- Daily insights generation based on collected data  
- RESTful API for frontend integration  

---

## Tech Stack

| Layer       | Tech                     |
|------------|--------------------------|
| Backend     | Python, Flask            |
| Database    | MongoDB                  |
| Auth        | Bcrypt, JWT (optional)   |
| API Design  | RESTful                  |

---

## Project Structure


vhc_backend/
├── analyze/
├── routes/
├── services/
├── app.py
├── config.py
├── run.py
├── requirements.txt
└── Readme.md


---

## Getting Started

### Prerequisites

- Python 3  
- MongoDB  
- Virtual environment tool (venv recommended)

---

### Installation

```bash
cd vhc_backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
Environment Configuration

Create a .env file:

MONGO_URI=mongodb://localhost:27017/vhc_db
SECRET_KEY=your-secret-key
Run the Server
python run.py

Server runs at:

http://localhost:5000/
API Overview
Method	Endpoint	Description
POST	/signup	Register user
POST	/login	Authenticate user
POST	/health/*	Submit health data
POST	/water/log	Log water intake
POST	/stress/analyze	Submit stress-related input
GET	/insights/day	Retrieve daily insights
Notes
The system uses simulated and user-input data.
It does not integrate real medical devices in this stage.
It does not provide medical advice or diagnosis.
Project Context

This backend is part of the Virtual Health Companion system developed for academic purposes. It demonstrates backend architecture, API design, and data processing within a health-related application scenario.