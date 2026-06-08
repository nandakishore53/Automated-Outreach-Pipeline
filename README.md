# Automated Outreach Pipeline

## Overview

This project automates the outreach workflow by integrating Ocean.io, Prospeo, and Brevo APIs.

The system:

* Accepts a target company domain
* Finds similar companies using Ocean.io
* Finds decision makers (CEO/Founder) using Prospeo
* Generates contact records
* Performs duplicate removal
* Displays a safety confirmation checkpoint
* Sends outreach emails using Brevo

## Features

* Ocean.io Company Discovery
* Prospeo Contact Discovery
* Contact Deduplication
* Safety Checkpoint Before Email Sending
* Modular Service-Based Architecture
* Brevo Email Integration
* Environment Variable Based Configuration

## Architecture

Input Domain
↓
Ocean.io API
↓
Similar Companies
↓
Prospeo API
↓
Decision Makers
↓
Email Generation
↓
Safety Checkpoint
↓
Brevo API
↓
Outreach Email

## Technologies Used

* Python
* Requests
* Ocean.io API
* Prospeo API
* Brevo API
* python-dotenv

## Setup

Install dependencies:

pip install -r requirements.txt

Create a .env file:

OCEAN_API_KEY=your_key
PROSPEO_API_KEY=your_key
BREVO_API_KEY=your_key

Run:

python main.py

## Sample Input

hubspot.com

## Sample Output

* Similar Companies Found
* Decision Makers Extracted
* Contact Summary Generated
* Safety Checkpoint Displayed
* Email Sending Triggered

## Author

Nanda Kishore
