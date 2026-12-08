\# Configure Nginx Reverse Proxy



This guide explains how to configure Nginx on the Web Tier EC2 instances to forward API requests to the Internal Application Load Balancer (ALB).



\## Architecture



The reverse proxy connects the frontend hosted on the Web Tier to the Flask backend running on the private App Tier instances.



\## Step 1: Open the Nginx Configuration



Connect to the Web Tier EC2 instance using AWS Systems Manager Session Manager.



Open the Nginx configuration file:



```bash

sudo nano /etc/nginx/nginx.conf

```



Update the appropriate `server` block to serve the frontend and forward API requests to the Internal Application Load Balancer.



\## Step 2: Configure the Reverse Proxy



Add or update the following location block inside the Nginx `server` block:



```nginx

location /api/ {

&#x20;   proxy\_pass http://INTERNAL\_ALB\_DNS/;

&#x20;   proxy\_set\_header Host $host;

&#x20;   proxy\_set\_header X-Real-IP $remote\_addr



