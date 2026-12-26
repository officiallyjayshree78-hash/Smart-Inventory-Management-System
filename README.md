Stock Intelligence | Smart Inventory Management System

Core Python · Streamlit · SQLite3 · Business Automation

Version: 1.0.0

Project Overview

Stock Intelligence is a modular inventory and business management application designed to address practical inventory challenges faced by retail businesses and small enterprises.

The application integrates Python-based business logic, persistent database storage and an interactive dashboard to simplify product management, stock monitoring and financial calculations.

Business Problem

Manual inventory management frequently results in inaccurate stock records, delayed reporting, calculation errors and insufficient visibility into product profitability.

This project demonstrates a software-driven approach to managing these challenges.

Key Features

- Interactive inventory dashboard
- Product registration and management
- Stock IN and Stock OUT operations
- Automated inventory valuation
- Product profitability calculations
- Low-stock monitoring and alerts
- Product search functionality
- CSV business report generation
- Persistent SQLite database storage
- Input validation and exception handling
- Activity logging
- Automated testing

Technology Stack

Technology| Implementation
Core Python| Backend and business logic
Streamlit| Interactive user interface
SQLite3| Persistent database
OOP| Modular application architecture
CSV| Business report generation
JSON| Application configuration
Unittest| Automated testing
GitHub| Source code management

System Architecture

User Interface → Input Validation → Business Logic → SQLite Database → Calculations → Business Reports

Core Python Concepts Implemented

- Variables and data types
- Conditional statements
- Loops and iterations
- Functions and modules
- Classes and objects
- Constructors and methods
- Exception handling
- File handling
- Standard and external libraries
- Database connectivity
- Modular programming
- Unit testing

Business Intelligence Calculations

- Inventory Value = Available Stock × Purchase Price
- Unit Profit = Selling Price − Purchase Price
- Potential Profit = Available Stock × Unit Profit
- Profit Margin = (Unit Profit / Selling Price) × 100

Potential profit represents estimated gross profit from available inventory, not realized net profit.

Project Structure

Smart-Inventory-Management-System/
├── .streamlit/
├── tests/
├── main.py
├── database.py
├── inventory.py
├── calculations.py
├── validation.py
├── reports.py
├── config.json
├── requirements.txt
├── START_PROJECT.bat
├── .gitignore
└── README.md

Installation and Execution

Install project dependencies:

python -m pip install -r requirements.txt

Launch the application:

python -m streamlit run main.py

Windows users can also use START_PROJECT.bat.

Testing

python -m unittest discover -s tests -v

Functional testing covers product registration, stock operations, database persistence, business calculations and dashboard interaction.

Business Applications

- Retail inventory management
- Small business stock monitoring
- Electronics store management
- Warehouse inventory tracking
- Product profitability analysis

Future Development

- Role-based authentication
- Supplier management
- REST API integration
- Barcode-based product tracking
- Advanced business analytics
- Cloud database integration

Developer

Developed by Jayshree

Core Python Developer | Business Automation | Software Development

This project is part of a professional learning portfolio focused on practical business problems and modular software engineering.

Project Status

Version 1.0.0 — Functional educational prototype.

Designed for portfolio demonstration and further development.

## Application Preview

### Executive Dashboard
![Dashboard](screenshots/dashboard.png)

### Product Registration
![Registration](screenshots/product-registration.png)

### Stock Management
![Stock](screenshots/stock-management.png)

### Business Reports
![Reports](screenshots/business-reports.png)

### Testing Evidence
![Testing](screenshots/testing.png)