# 🚘 Vehicle Class Project

This project demonstrates **Object-Oriented Programming (OOP)** in Python using a base `Vehicle` class and three specialized subclasses: `Car`, `Bike`, and `Truck`.  
It shows how **inheritance** and **method overriding** work in practice.

---

## 📂 File Overview

The file contains:

- **Vehicle (Base Class)**
  - Attributes: `brand`, `speed`, `fuel`
  - Methods:
    - `start()` → Starts the vehicle
    - `stop()` → Stops the vehicle
    - `refuel(amount)` → Adds fuel and prints updated fuel level

- **Car (Subclass of Vehicle)**
  - Extra attribute: `doors`
  - Overrides `start()` with car-specific behavior

- **Bike (Subclass of Vehicle)**
  - Extra attribute: `bike_type` (e.g., sports, cruiser)
  - Overrides `start()` with bike-specific behavior

- **Truck (Subclass of Vehicle)**
  - Extra attribute: `capacity` (in tons)
  - Overrides `start()` with truck-specific behavior
                    
---

## ▶️ How to Run

1. Save the code in a file named `vehicle.py`.
2. Run the file in your terminal:

```bash
python vehicle.py


