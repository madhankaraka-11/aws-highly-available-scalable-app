# AWS Highly Available & Scalable Web Application

A cloud-based web application built using **Python FastAPI and AWS services**, designed to demonstrate high availability, scalability, database integration, file storage, and monitoring.

## Architecture

**Request flow:**

User → Application Load Balancer → EC2 Auto Scaling Group → FastAPI → Amazon RDS PostgreSQL

File uploads are stored in Amazon S3.

## Technologies Used

- **Backend:** Python, FastAPI
- **Database:** PostgreSQL, Amazon RDS, SQLAlchemy
- **Compute:** Amazon EC2
- **Load Balancing:** Application Load Balancer
- **Scaling:** EC2 Auto Scaling Group
- **Storage:** Amazon S3
- **Monitoring:** Amazon CloudWatch
- **Notifications:** Amazon SNS
- **Version Control:** Git and GitHub

## Features

- REST API with CRUD operations.
- PostgreSQL database integration.
- FastAPI deployment on EC2.
- Application Load Balancer for distributing traffic.
- Auto Scaling Group with automatic EC2 instance replacement.
- File upload API integrated with Amazon S3.
- CloudWatch alarms for CPU utilization, unhealthy hosts, and application errors.
- SNS email notifications.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| GET | `/health` | Health check |
| POST | `/users/` | Create user |
| GET | `/users/` | Get all users |
| GET | `/users/{user_id}` | Get user by ID |
| PUT | `/users/{user_id}` | Update user |
| DELETE | `/users/{user_id}` | Delete user |
| POST | `/files/upload` | Upload file to S3 |

## AWS Services Configuration

- EC2 instances deployed in multiple Availability Zones.
- Application Load Balancer forwards HTTP traffic to the target group.
- Auto Scaling Group maintains the configured instance capacity.
- Amazon RDS PostgreSQL provides managed database storage.
- Amazon S3 stores uploaded files.
- CloudWatch monitors application infrastructure.
- SNS sends alarm notifications.

## Local Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/madhankaraka-11/aws-highly-available-scalable-app.git
   cd aws-highly-available-scalable-app
   ```

2. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

3. Activate it on Windows:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file using `.env.example` and configure your own database and S3 settings.

6. Start the application:

   ```bash
   uvicorn app.main:app --reload
   ```

7. Open Swagger UI:

   `http://127.0.0.1:8000/docs`

## Security

- AWS resources use IAM roles for application access.
- S3 public access is blocked.
- Environment variables are excluded from Git.
- AWS private keys and secrets must never be committed.

## Future Improvements

- Configure HTTPS using AWS Certificate Manager.
- Add automated CPU-based scaling policies.
- Integrate CloudWatch application logs.
- Improve deployment automation using CI/CD.

## Author

**Madhan**

AWS Cloud Engineering Portfolio Project.




## AWS Architecture

The application uses a highly available and scalable AWS architecture.

### AWS Services
- Amazon EC2 – Runs the FastAPI backend.
- Application Load Balancer – Distributes incoming traffic.
- Auto Scaling Group – Maintains EC2 instance capacity.
- Amazon RDS PostgreSQL – Stores application data.
- Amazon S3 – Stores uploaded files.
- IAM Role – Provides secure AWS permissions.
- Amazon CloudWatch – Monitors AWS resources.
- Amazon SNS – Sends alarm notifications.


### Architecture Diagram

```mermaid
flowchart TD
    U[Users / Internet] --> ALB[Application Load Balancer]
    ALB --> TG[Target Group]

    TG --> EC2A[EC2 Instance 1 - AZ 2a]
    TG --> EC2B[EC2 Instance 2 - AZ 2b]

    EC2A --> RDS[(Amazon RDS PostgreSQL)]
    EC2B --> RDS

    EC2A --> S3[(Amazon S3)]
    EC2B --> S3

    EC2A --> CW[CloudWatch]
    EC2B --> CW
    ALB --> CW
    RDS --> CW

    CW --> SNS[Email Notifications - SNS]
    
    ASG[Auto Scaling Group] -. Manages .-> EC2A
    ASG -. Manages .-> EC2B
```


