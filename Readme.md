# Assignment 3: Technical Challenge — Production Reliability & Security Hardening

## **Overview**

You have been provided with a legacy **"Database Maintenance Tool."** Its job is to connect to a PostgreSQL database, identify logs older than a specific threshold, and perform a cleanup.

We are using **Docker Compose** to run both the application and the Database (`postgres:15-alpine`) together.

* **Source Code URL:** `devops-exam`

---

## **Scenario**

Currently, the system is unstable. During testing, we noticed that if the database has been running for a while, the app works. However, when running `docker-compose down && docker-compose up`, the application crashes immediately because the database takes a few seconds to initialize while the application tries to connect instantly.

### **Scenario**
> **Constraint:** You can edit any files in this project **except** the following section in `docker-compose.yaml`:
> ```yaml
> database:
>   image: postgres:15-alpine
>   command: sh -c "sleep 0.1 && docker-entrypoint.sh postgres"
> 
> ```
> 
> 

### **Basic Usage**

```bash
# Start the application and database
docker-compose up

# Stop and remove containers
docker-compose down

```

---

## **Part 1: Troubleshooting**

* **Service Discovery:** The application currently tries to connect to `localhost`. You must fix the networking so the app can find the database service within the Docker network.
* **Fix the Crash:** The application crashes immediately on startup. Fix this crash using whatever logic you think is appropriate to make the system work.

---

## **Part 2: Reliability & Improvement**

To solve the startup crash, you must implement **"Site Reliability Engineering" (SRE)** logic:

### **1. Resilient Connection**

Implement a robust connection strategy with **retry logic** that handles database startup delays and connection failures gracefully.

### **2. Structured Logging**

Implement proper logging practices to replace basic `print` statements and provide meaningful operational visibility.

### **3. Configuration Management**

All sensitive data and configuration must be properly managed and secured, including database credentials, hostnames, and application settings.

* **Cleanup Threshold:** The app currently has `CLEANUP_THRESHOLD_DAYS` hardcoded. Make this configurable with a default of **30 days**.
* **Crucial Detail:** If set to **0**, the app must log a `CRITICAL` error and **refuse to start**, as this would delete all logs including today's.

### **4. Security Hardening**

The application contains security vulnerabilities that must be addressed, particularly in the containerization approach (e.g., user privileges, image security).

### **5. Image Optimization**

Optimize the `Dockerfile` by using a **minimal base image** to reduce the attack surface and image size.

---