## Overview

This project is a robust QA Automation Framework built using **Python, Selenium, and PyTest**, following the **Page Object Model (POM)** design pattern.

It simulates real world QA practices by covering both **UI automation (end-to-end user flows)** and **API testing**, with a focus on scalability, maintainability, and reusability.



## Tech Stack

* **Language:** Python
* **UI Automation:** Selenium WebDriver
* **Test Framework:** PyTest
* **API Testing:** Requests
* **Design Pattern:** Page Object Model (POM)
* **CI/CD Ready:** Jenkins (integration ready)
* **Version Control:** Git



## Project Structure

qa_automation_framework/  
│  
├── tests/              # UI & API test cases  
├── pages/              # Page Object classes  
├── utils/              # WebDriver setup & utilities  
├── config/             # Configuration files  
├── conftest.py         # PyTest fixtures & setup  
├── requirements.txt    # Project dependencies  
├── pytest.ini          # PyTest configuration  
└── README.md           # Project documentation



## Test Coverage

### UI Automation (SauceDemo)

#### Login Scenarios

* Valid login
* Invalid username
* Invalid password
* Empty credentials

#### Product & Cart

* Add single item to cart
* Add multiple items
* Remove item from cart
* Verify cart badge count
* Product sorting (Low → High)
* Product sorting (High → Low)

#### Checkout Flow

* Successful checkout
* Missing first name validation
* Missing postal code validation
* Order confirmation verification

#### Session Management

* Logout functionality
* Session reset validation



### API Testing (ReqRes)

* Get single user
* Get list of users
* Create new user
* Validate user not found (404)



## How to Run

### 1. Clone the Repository

git clone https://github.com/K-Sushant/qa_automation_framework.git  
cd qa_automation_framework

### 2. Install Dependencies

pip install -r requirements.txt

### 3. Execute Tests

pytest



## Key Highlights

* Automated **15+ UI test scenarios**
* Covered **API validation across multiple endpoints**
* Implemented **Page Object Model (POM)** for scalability
* Designed reusable and modular test structure
* Easily extendable for CI/CD pipelines



## Future Enhancements

* Integrate with Jenkins for CI/CD execution
* Add Allure reporting for test visualization
* Enable cross-browser testing
* Dockerize test execution environment



## Author

**Sushant Karmakar**  
QA Automation Engineer
