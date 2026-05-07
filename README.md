GitHub OAuth 2.0 Integration
Course: System Integration and Architecture

Lab Activity: Securing APIs using OAuth 2.0 with GitHub

1. Project Overview
This project demonstrates how to implement the OAuth 2.0 Authorization Code Flow using Python and the Flask framework. It integrates GitHub as a third-party Identity Provider (IdP) to authenticate users and secure private API endpoints.

2. Features
Custom Login Interface: A landing page to initiate the authentication process.

Secure API Endpoint: The /profile route is protected; it requires a valid session to access.

User Data Retrieval: Fetches and displays the user's GitHub profile data and avatar.

Session Management: Uses Flask sessions to maintain user state and handle logouts.

3. Technology Stack
Language: Python 3.14

Web Framework: Flask

OAuth Library: Authlib

External API: GitHub REST API

4. Setup and Installation
Prerequisites
Ensure you have Python installed. Verify by running:

Bash
py --version
Installation
Install the required dependencies:

Bash
py -m pip install flask authlib requests
Configure your GitHub credentials in app.py:

client_id: 'Your_ID_Here'

client_secret: 'Your_Secret_Here'

Running the Application
Start the development server:

Bash
py app.py
Visit http://localhost:5000/login in your browser.

5. Lab Objectives Met
Implemented GitHub OAuth login.
Secured /profile with a 401 Unauthorized check.
Successfully demonstrated session termination via /logout.
Integrated GitHub Avatar display on the protected profile page.