# Virtual Health Companion (VHC)

Virtual Health Companion (VHC) is an academic health monitoring system designed to support users in tracking and understanding their daily biometric data. The system focuses on visualising health metrics and providing basic insights to promote healthier lifestyle habits.

---

## Overview

The application simulates a digital health companion that collects and displays key health indicators such as step count, heart rate, sleep patterns, and hydration levels. The system is designed as a prototype to demonstrate concepts of health data tracking, user interaction, and system design.

---

## Features

- User health dashboard with data visualisation  
- Tracking of key metrics:
  - Step count  
  - Heart rate  
  - Sleep duration  
  - Water intake  
- Basic stress estimation based on user input and health data  
- Manual data input for flexibility  
- Trend visualisation (daily/weekly)  
- Alerts based on threshold values  

---

## Tech Stack

- **Frontend:** Flutter + Dart  
- **Android Integration:** Kotlin + Health Connect  
- **Backend:** Flask (Python)  
- **Database:** MongoDB  

---

## Project Context

This project was developed as part of an academic coursework assignment.  
It demonstrates the design and implementation of a health monitoring system using modern development technologies.

The system uses simulated and user-provided data rather than real medical datasets and does not provide medical advice or diagnosis.

---

## Getting Started

### Prerequisites

- Flutter SDK  
- Android Studio or VS Code  
- Android device or emulator  
- Python 3 (for backend)

### Installation

```bash
git clone <your-repo-link>
cd vhc
flutter pub get
flutter run