# End-to-End DevSecOps Project

This project demonstrates a secure-by-default cloud infrastructure using IaC, CI/CD, containerization, and AI-based security remediation.

## Project Structure

```
.
├── app
│   ├── app.py
│   └── requirements.txt
├── docker-compose.yml
├── Dockerfile
├── Jenkinsfile
└── terraform
    └── main.tf
```

## How to Run

1.  **Prerequisites:**
    *   Docker
    *   Docker Compose

2.  **Start the services:**

    ```bash
    docker-compose up --build -d
    ```

    *   Web application will be running at `http://localhost:5000`
    *   Jenkins will be running at `http://localhost:8080`

3.  **Configure Jenkins:**
    *   Open Jenkins at `http://localhost:8080`
    *   Create a new "Pipeline" job.
    *   In the "Pipeline" section, select "Pipeline script from SCM".
    *   Select "Git" as the SCM.
    *   Enter the repository URL: `https://github.com/mahesh-chauhan/assignmentLenDen.git`
    *   Click "Save".

4.  **Run the pipeline:**
    *   Click "Build Now" to run the pipeline.

## CI/CD Pipeline

The CI/CD pipeline is defined in the `Jenkinsfile` and has the following stages:

1.  **Checkout:** Clones the source code from the Git repository.
2.  **Infrastructure Security Scan:** Scans the Terraform code for security vulnerabilities using Trivy.
3.  **Terraform Plan:** Initializes Terraform and creates a plan.

## Security Vulnerability and Remediation

The initial `terraform/main.tf` file contains a security vulnerability where the SSH port (22) is open to the world (`0.0.0.0/0`).

The CI/CD pipeline is designed to detect this vulnerability using Trivy.

The corrected `terraform/main.tf` file restricts SSH access to a specific IP address (`10.0.0.5/32`), mitigating the risk.
