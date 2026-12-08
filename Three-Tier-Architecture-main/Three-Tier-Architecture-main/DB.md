\# Amazon RDS MySQL Configuration and Flask Database Integration



\## Project Overview



This document describes the configuration of Amazon RDS MySQL and its integration with the Flask application deployed on private EC2 instances as part of the AWS Three-Tier Architecture project.



\## 1. Amazon RDS Configuration



An Amazon RDS MySQL database instance was created in the AWS Asia Pacific (Sydney) region (ap-southeast-2).



Database configuration:



| Parameter | Configuration |

|---|---|

| Database Engine | MySQL |

| Database Instance | feedback-db |

| Database Name | feedbackdb |

| Master Username | admin |

| Database Port | 3306 |

| Deployment | Private Subnets |



The database endpoint is kept private and is not published in this repository.



\## 2. Connect to Amazon RDS



From a private Application EC2 instance, connect to the RDS database using the MySQL client:



```bash

mysql -h "$DB\_HOST" -u "$DB\_USER" -p

```



Enter the database password when prompted.



The connection uses the private RDS endpoint and the appropriate EC2 security group permissions.



\## 3. Create the Application Database



Inside the MySQL shell, create the database:



```sql

CREATE DATABASE feedbackdb;

```



Select the database:



```sql

USE feedbackdb;

```



\## 4. Create the Feedback Table



Create the table used to store submitted feedback:



```sql

CREATE TABLE feedback (

&#x20;   id INT AUTO\_INCREMENT PRIMARY KEY,

&#x20;   name VARCHAR(100),

&#x20;   email VARCHAR(100),

&#x20;   feedback TEXT,

&#x20;   created TIMESTAMP DEFAULT CURRENT\_TIMESTAMP

);

```



\## 5. Verify Database Structure



Check the available tables:



```sql

SHOW TABLES;

```



View the feedback table structure:



```sql

DESCRIBE feedback;

```



The feedback table contains the following columns:



| Column | Data Type | Description |

|---|---|---|

| id | INT | Auto-increment primary key |

| name | VARCHAR(100) | Submitter's name |

| email | VARCHAR(100) | Submitter's email |

| feedback | TEXT | Submitted feedback |

| created | TIMESTAMP | Record creation time |



\## 6. Configure Flask Database Connectivity



The Flask application uses PyMySQL to communicate with Amazon RDS.



Database connection settings are supplied through environment variables:



\- DB\_HOST – Amazon RDS endpoint

\- DB\_USER – Database username

\- DB\_PASSWORD – Database password

\- DB\_NAME – Application database name (feedbackdb)



Credentials should not be hardcoded into application source files or committed to a public GitHub repository.



\## 7. Test Feedback Submission



The Flask application exposes a POST endpoint at `/submit`.



Example test request:



```bash

curl -X POST http://localhost:5000/submit \\

\-H "Content-Type: application/json" \\

\-d '{

&#x20;   "name": "Test User",

&#x20;   "email": "test@example.com",

&#x20;   "feedback": "Testing RDS integration"

}'

```



Expected successful response:



```json

{

&#x20;   "message": "Feedback submitted successfully!"

}

```



\## 8. Verify Stored Feedback Records



Connect to the RDS database and select the application database:



```sql

USE feedbackdb;

```



Retrieve the stored feedback records:



```sql

SELECT \* FROM feedback;

```



Successfully stored records confirm that feedback submissions have reached the Amazon RDS database.



\## 9. Three-Tier Database Communication



The database integration follows this architecture:



```text

&#x20;         Web Tier

&#x20;             |

&#x20;             v

&#x20;     Internal Application ALB

&#x20;             |

&#x20;             v

&#x20;      Flask Application

&#x20;       

