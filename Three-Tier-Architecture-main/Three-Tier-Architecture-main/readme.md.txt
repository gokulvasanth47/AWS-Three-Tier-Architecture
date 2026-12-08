# AWS Three-Tier Architecture – Feedback Application

## Project Overview

This project demonstrates the design and deployment of a scalable, secure, and highly available three-tier web application using Amazon Web Services (AWS).

The application allows users to submit feedback through a web interface. Feedback is processed by a Python Flask backend and stored in an Amazon RDS MySQL database.

## Architecture

The project consists of three main tiers:

1. **Web Tier:** Public EC2 instances running Nginx, distributed through a Public Application Load Balancer.
2. **Application Tier:** Private EC2 instances running a Python Flask application, accessed through an Internal Application Load Balancer.
3. **Database Tier:** Amazon RDS MySQL database hosted in private subnets.

## AWS Services Used

- Amazon VPC
- Public and Private Subnets
- Internet Gateway
- NAT Gateway
- Amazon EC2
- Application Load Balancer
- Amazon RDS MySQL
- Security Groups
- Network ACLs
- AWS Systems Manager Session Manager

## Technologies

- Ubuntu Linux
- Amazon Linux
- Python 3
- Flask
- PyMySQL
- Nginx
- MySQL
- HTML, CSS and JavaScript
- Git and GitHub

## Application Workflow

1. Users access the application through the Public Application Load Balancer.
2. Nginx serves the frontend feedback form.
3. API requests are forwarded to the Internal Application Load Balancer.
4. The Internal ALB distributes requests to the private Flask application servers.
5. Flask processes the submitted feedback.
6. Feedback records are stored in Amazon RDS MySQL.

## Project Structure

```text
AWS-Three-Tier-Architecture/
│
├── App.md
├── DB.md
├── app.py
├── index.html
├── nginx.conf
├── proxy.md
└── README.md
```

## Application Access

**Public Application URL:**

http://Web-Tier-ALB-1624010029.ap-southeast-2.elb.amazonaws.com

## Features

- Three-tier cloud architecture
- Load balancing across application instances
- Nginx reverse proxy configuration
- Flask REST API
- MySQL database integration
- Feedback submission and storage
- Private application and database networking

## Learning Outcomes

- Designing AWS VPC networking
- Deploying EC2 instances across Availability Zones
- Configuring Application Load Balancers
- Implementing Nginx reverse proxy
- Developing Flask backend APIs
- Connecting Flask applications to Amazon RDS
- Managing AWS security groups and network access

## Region

AWS Asia Pacific (Sydney) – `ap-southeast-2`

## Acknowledgement

This project was developed as a hands-on learning exercise to understand AWS cloud infrastructure, networking, application deployment, and database integration.