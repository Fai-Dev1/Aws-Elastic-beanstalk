
# AWS Elastic Beanstalk — Scalable Web Application

![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Application-000000?style=for-the-badge&logo=flask&logoColor=white)
![Linux](https://img.shields.io/badge/Amazon_Linux-2023-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Status](https://img.shields.io/badge/Deployment-Successful-2EA44F?style=for-the-badge)
![Auto Scaling](https://img.shields.io/badge/Auto_Scaling-Validated-2EA44F?style=for-the-badge)

## Project Overview

A scalable cloud-based web application deployed on AWS Elastic Beanstalk using Python Flask.

This project demonstrates hands-on experience in cloud infrastructure provisioning, application deployment, load balancing, automatic scaling, network configuration, and application health monitoring.

The infrastructure dynamically adjusts its capacity based on CPU utilization to accommodate changes in application workload.

## Application Preview

Local preview of the personalized Flask web application.

![Application Interface](screenshots/application.png)



## Project Objectives

- Deploy a Python Flask application on AWS Elastic Beanstalk.
- Configure an Application Load Balancer.
- Implement CPU-based Auto Scaling.
- Configure IAM roles and network security.
- Monitor infrastructure and application health.
- Perform load testing to validate Scale Out and Scale In.
- Verify application availability and health check responses.

## Architecture

```mermaid
flowchart TD
    U[Users] --> ALB[Application Load Balancer]

    subgraph AWS[AWS Cloud - Ohio Region]
        ALB --> TG[Target Group]

        subgraph ASG[Auto Scaling Group - Min 1 / Max 2]
            TG --> EC1[EC2 Instance 1 - Flask]
            TG -. During Scale Out .-> EC2[EC2 Instance 2 - Flask]
        end

        EB[AWS Elastic Beanstalk] -. Manages .-> ALB
        EB -. Manages .-> ASG

        EC1 --> CW[Amazon CloudWatch]
        EC2 --> CW
        CW -. Scaling Policies .-> ASG
    end
```

### Request Flow

1. Users send HTTP requests to the application.
2. The Application Load Balancer receives incoming traffic.
3. Requests are forwarded to registered targets.
4. Healthy EC2 instances process requests using the Flask application.
5. CloudWatch monitors CPU utilization.
6. Auto Scaling adjusts the number of EC2 instances according to the configured scaling policies.

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| AWS Elastic Beanstalk | Application deployment and environment management |
| Amazon EC2 | Application hosting and compute resources |
| Application Load Balancer | Incoming traffic distribution |
| EC2 Auto Scaling | Dynamic infrastructure capacity management |
| Amazon CloudWatch | Resource monitoring and scaling alarms |
| Amazon VPC | Virtual network infrastructure |
| AWS IAM | Identity, access, and resource permissions |

## Technologies and Tools

- Python 3.11
- Flask
- Amazon Linux 2023
- AWS Management Console
- Visual Studio Code
- Windows PowerShell
- GitHub
- HTML and CSS

## Infrastructure Configuration

| Component | Configuration |
|---|---|
| AWS Region | US East (Ohio) - us-east-2 |
| Platform | Python 3.11 |
| Operating System | Amazon Linux 2023 |
| Environment Tier | Web Server Environment |
| Environment Type | Load Balanced |
| Load Balancer | Application Load Balancer |
| Listener | HTTP - Port 80 |
| Minimum Capacity | 1 EC2 Instance |
| Maximum Capacity | 2 EC2 Instances |
| Initial Desired Capacity | 1 EC2 Instance |
| Scaling Metric | CPU Utilization |
| Scale Out Threshold | CPU > 70% |
| Scale In Threshold | CPU < 30% |
| Health Check Path | /health |
| Health Check Response | HTTP 200 OK |

## Security Configuration

The infrastructure uses AWS IAM and network security controls to manage resource permissions and application access.

- IAM Service Role for Elastic Beanstalk resource management.
- IAM Instance Profile for EC2 resource permissions.
- Security Groups for network access control.
- VPC and subnet configuration.
- HTTP access through the Application Load Balancer.
- Application health checks for registered targets.

## Auto Scaling Configuration

The application infrastructure was configured to dynamically adjust compute capacity based on CPU utilization.

### Scale Out

When CPU utilization exceeds the configured upper threshold of 70% and the scaling policy conditions are met, the Auto Scaling Group launches an additional EC2 instance.

### Scale In

When CPU utilization falls below the configured lower threshold of 30% and the scaling policy conditions are met, the Auto Scaling Group reduces the number of instances while maintaining the minimum configured capacity.

```mermaid
flowchart LR
    A[1 EC2 Instance] --> B[CPU Above 70%]
    B --> C[Scale Out]
    C --> D[2 EC2 Instances]
    D --> E[CPU Below 30%]
    E --> F[Scale In]
    F --> G[1 EC2 Instance]
```

## Load Testing and Auto Scaling Validation

Load testing was performed to validate the automatic scaling behavior of the infrastructure.

The Auto Scaling Group successfully increased its capacity from one EC2 instance to two instances when CPU utilization exceeded the configured threshold.

After the workload decreased, the infrastructure automatically scaled back to one EC2 instance.

| Test Scenario | Expected Behavior | Result |
|---|---|---|
| Increased CPU Load | Scale Out from 1 to 2 EC2 instances | Passed |
| Decreased CPU Load | Scale In from 2 to 1 EC2 instance | Passed |
| Application Health Check | HTTP 200 OK | Passed |
| Target Group Health | Healthy | Passed |
| Application Accessibility | Successful HTTP access | Passed |

## Application Health Monitoring

The Flask application provides a dedicated health check endpoint.

**Endpoint**

```http
GET /health
```

**Expected Response**

```text
HTTP 200 OK

OK
```

The Application Load Balancer uses this endpoint to evaluate the health of registered EC2 targets.

Amazon CloudWatch monitors infrastructure metrics and supports the configured Auto Scaling policies.

## Project Structure

```text
Aws-Elastic-beanstalk/
├── application.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Fai-Dev1/Aws-Elastic-beanstalk.git
```

### 2. Navigate to the project directory

```bash
cd Aws-Elastic-beanstalk
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Flask application

```bash
python application.py
```

### 5. Access the application

```text
http://localhost:5000
```

### 6. Verify the health endpoint

```text
http://localhost:5000/health
```

## Implementation Results

- Successfully deployed a Python Flask application on AWS Elastic Beanstalk.
- Configured an Application Load Balancer.
- Configured EC2 Auto Scaling with minimum and maximum capacity limits.
- Successfully performed load testing.
- Validated automatic Scale Out and Scale In.
- Confirmed dynamic capacity adjustment from one to two EC2 instances and back to one.
- Verified healthy load balancer targets.
- Verified successful HTTP 200 health check responses.
- Configured CloudWatch monitoring and scaling alarms.
- Implemented IAM-based resource permissions.

## Key Skills Demonstrated

- Cloud Infrastructure
- AWS Application Deployment
- Infrastructure Scalability
- Elasticity
- Load Balancing
- Auto Scaling
- Cloud Monitoring
- Network Security
- Identity and Access Management
- Load Testing
- Application Health Monitoring
- Cloud Troubleshooting

## Future Improvements

- Configure HTTPS using AWS Certificate Manager.
- Deploy application instances in private subnets.
- Implement a CI/CD pipeline for automated deployments.
- Enable centralized application logging.
- Implement Infrastructure as Code using Terraform.
- Improve application-level redundancy across Availability Zones.

## References

- [AWS Skill Builder](https://skillbuilder.aws/)
- [AWS Elastic Beanstalk Documentation](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/Welcome.html)
- [Amazon EC2 Auto Scaling Documentation](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

---

## Author

### Fai Alharbi

Cloud & DevOps Engineering

Personal portfolio implementation based on hands-on AWS training.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Fai_Alharbi-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/engfai/)

[![GitHub](https://img.shields.io/badge/GitHub-Fai--Dev1-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Fai-Dev1)

---

Built with Python Flask and deployed on AWS.
