# AWS Elastic Beanstalk | Scalable Web Application

![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)

## Project Overview

A scalable web application deployment project using AWS Elastic Beanstalk, demonstrating cloud infrastructure provisioning, load balancing, automatic scaling configuration, health monitoring, and automatic instance recovery.

## Project Objectives

- Deploy a Python Flask web application.
- Provision managed AWS infrastructure.
- Configure Application Load Balancer.
- Configure CPU-based Auto Scaling policies.
- Monitor infrastructure using Amazon CloudWatch.
- Validate application health.
- Test automatic EC2 instance replacement.

## Architecture

```mermaid
flowchart TD
    A[Users] --> B[Application Load Balancer]
    B --> C[EC2 - Flask Application]
    D[Auto Scaling Group] --> C
    C --> E[Amazon CloudWatch]
    E --> D
    F[AWS Elastic Beanstalk] -. Manages .-> B
    F -. Manages .-> D
```

## Technologies

| Technology | Purpose |
|---|---|
| AWS Elastic Beanstalk | Application deployment and environment management |
| Amazon EC2 | Application hosting |
| Application Load Balancer | Traffic distribution |
| Auto Scaling Group | Capacity management and instance recovery |
| Amazon CloudWatch | Monitoring and metrics |
| AWS IAM | Access and permissions management |
| Python Flask | Web application development |
| Amazon Linux 2023 | Operating system |

## Environment Configuration

| Configuration | Value |
|---|---|
| AWS Region | US East - Ohio (us-east-2) |
| Environment Type | Load Balanced |
| Platform | Python 3.11 |
| Operating System | Amazon Linux 2023 |
| Minimum Instances | 1 |
| Maximum Instances | 2 |
| Scale-Out CPU Threshold | 70% |
| Scale-In CPU Threshold | 30% |
| Health Check Path | /health |
| Protocol | HTTP |
| Port | 80 |

## Application Preview

The repository contains a personalized portfolio version of the Flask application, tested locally.

![Application Preview](screenshots/application.png)

## Deployment and Infrastructure Validation

### 1. Elastic Beanstalk Environment

The environment was successfully deployed and reported a healthy status.

![Environment Health](screenshots/environment-health.png)

### 2. Application Load Balancer

An Application Load Balancer was provisioned to distribute incoming traffic.

![Load Balancer](screenshots/load-balancer.png)

### 3. Target Group Health

The registered EC2 target successfully passed the configured health checks.

![Target Group](screenshots/target-group.png)

### 4. Auto Scaling Configuration

The Auto Scaling Group was configured with a minimum capacity of one instance and a maximum capacity of two instances.

![Auto Scaling](screenshots/auto-scaling.png)

### 5. CloudWatch Monitoring

Amazon CloudWatch was used to monitor CPU utilization and infrastructure performance.

![CloudWatch](screenshots/cloudwatch.png)

### 6. Scaling Activity

The Auto Scaling activity history confirmed successful initial instance provisioning.

![Scaling Activity](screenshots/scaling-activity.png)

### 7. Application Health Check

The application health endpoint successfully returned HTTP 200 OK.

![Health Check](screenshots/health-check.png)

## Self-Healing Validation

A manual EC2 termination test was performed to validate automatic instance replacement.

The Auto Scaling Group detected the unavailable instance and automatically launched a replacement without manual provisioning.

| Test | Result |
|---|---|
| Manual EC2 Termination | Successful |
| Automatic Failure Detection | Successful |
| Replacement Instance Launch | Successful |
| Automatic Instance Replacement | Verified |

![Self-Healing Validation](screenshots/self-healing.png)

This demonstrates the environment's self-healing capabilities and automated infrastructure recovery.

## Run Locally

Clone the repository:

```bash
git clone https://github.com/Fai-Dev1/Aws-Elastic-beanstalk.git
cd Aws-Elastic-beanstalk
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python application.py
```

Open:

- Application: http://localhost:5000
- Health Check: http://localhost:5000/health

## Project Outcomes

- Successful cloud application deployment.
- Managed infrastructure provisioning.
- Application Load Balancer configuration.
- CPU-based Auto Scaling configuration.
- Infrastructure and application health monitoring.
- Verified automatic EC2 instance replacement.

## Future Improvements

- Document CPU-based scale-out and scale-in under sustained load.
- Verify application availability after instance replacement.
- Configure HTTPS using AWS Certificate Manager.
- Implement CI/CD automation.
- Improve network security using private subnets.
- Automate infrastructure provisioning using Terraform.

## References

- [AWS Skill Builder](https://skillbuilder.aws/)
- [AWS Elastic Beanstalk Documentation](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/Welcome.html)

## Author

**Fai Alharbi**

Cloud & DevOps Enthusiast

[GitHub](https://github.com/Fai-Dev1)

---

Developed as part of a hands-on AWS cloud training project, with a personalized application version for my professional portfolio.

