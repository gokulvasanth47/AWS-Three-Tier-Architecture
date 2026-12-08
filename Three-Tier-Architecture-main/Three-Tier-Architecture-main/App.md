\# Flask Application Setup on Ubuntu EC2



\## Project Overview



This document describes the installation and configuration of the Flask application on Ubuntu EC2 instances as part of the AWS Three-Tier Architecture project.



The Application Tier hosts the Flask backend, communicates with Amazon RDS, and receives requests through the Internal Application Load Balancer.



\## 1. Update the System



Update the Ubuntu package repositories:



```bash

sudo apt update

sudo apt upgrade -y

```



\## 2. Install Python and Required Packages



Install Python pip and virtual environment support:



```bash

sudo apt install python3-pip python3-venv python3-full -y

```



Verify Python:



```bash

python3 --version

```



\## 3. Create and Activate a Virtual Environment



Create the project virtual environment:



```bash

python3 -m venv app-venv

```



Activate it:



```bash

. app-venv/bin/activate

```



\## 4. Install Python Dependencies



Install the application dependencies:



```bash

pip install Flask PyMySQL gunicorn

```



The application uses:



\- Flask – Backend web framework

\- PyMySQL – MySQL database connectivity

\- Gunicorn – Python WSGI server



\## 5. Install MySQL Client



Install the MySQL client for connecting to Amazon RDS:



```bash

sudo apt install default-mysql-client -y

```



Verify:



```bash

mysql --version

```



\## 6. Configure the Flask Application



The application source file is `app.py`.



The Flask application provides:



\- `/` – Application health-check endpoint

\- `/submit` – Accepts feedback submissions through HTTP POST requests



The application connects to the Amazon RDS MySQL database named `feedbackdb`.



Database connection details should be supplied using environment variables rather than hardcoded credentials.



Required environment variables:



\- `DB\\\_HOST`

\- `DB\\\_USER`

\- `DB\\\_PASSWORD`

\- `DB\\\_NAME`



\## 7. Run the Flask Application



Activate the virtual environment and navigate to the project directory:



```bash

cd \\\~/Three-Tier-Architecture

. app-venv/bin/activate

```



Start Flask:



```bash

python app.py

```



The application listens on:



```text

0.0.0.0:5000

```



\## 8. Verify the Application



Test the local Flask application:



```bash

curl -i http://localhost:5000/

```



Expected response:



```json

{"status":"Flask is running"}

```



A successful response should return HTTP 200 OK.



\## 9. Application Tier Integration



The Flask EC2 instances are registered with the Application Tier Target Group.



The Internal Application Load Balancer distributes incoming requests to the registered application instances.



The Web Tier Nginx servers forward API requests to the Internal Application Load Balancer.



\## Conclusion



The Flask application was configured on Ubuntu EC2 instances and integrated with Amazon RDS.



The Application Tier communicates with the Web Tier through the Internal Application Load Balancer, completing the backend component of the AWS Three-Tier Architecture.

