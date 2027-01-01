# Automated Resume Screener & Career Matcher
### Cloud Computing Project-Based Learning (PBL)

<p align="center">
  <strong>A cloud-deployed web application for resume screening and job-description matching</strong>
</p>

---

## 1. Project Overview

The **Automated Resume Screener & Career Matcher** is a cloud-based web application designed to help recruiters evaluate candidate resumes against job descriptions.

Recruiters upload a job description and a candidate resume in PDF or DOCX format. The application extracts text from both documents, identifies technical skills, compares the candidate's skills with the job's required skills, calculates a matching percentage, and stores the documents and screening results.

The application uses a Flask backend, PostgreSQL database, private cloud object storage, Docker containerization, and cloud deployment.

## 2. Problem Statement

Recruiters may need to review a large number of resumes manually to identify candidates who meet a job's technical requirements.

Manual screening can be time-consuming and may result in inconsistent comparisons.

This project addresses that problem by providing a structured workflow to:

- Process resumes and job descriptions.
- Identify technical skills.
- Compare required skills with candidate skills.
- Calculate a matching percentage.
- Display matched and missing skills.
- Store screening records for later reference.

## 3. Project Objectives

1. Develop a web-based resume screening application.
2. Support PDF and DOCX document uploads.
3. Extract text and identify predefined technical skills.
4. Compare candidate skills against job requirements.
5. Calculate a transparent matching percentage.
6. Store documents in private object storage.
7. Store structured records in PostgreSQL.
8. Containerize the application using Docker.
9. Deploy the application using cloud infrastructure.
10. Demonstrate cloud computing concepts through a working application.

## 4. Technology Stack

| Component | Technology | Purpose |
|---|---|---|
| Programming language | Python 3.11 | Application logic |
| Backend | Flask | Web server and REST API |
| Frontend | HTML, CSS, JavaScript | User interface |
| PDF processing | PyMuPDF | PDF text extraction |
| DOCX processing | python-docx | Word document extraction |
| Database | PostgreSQL | Structured data storage |
| ORM | SQLAlchemy | Database operations |
| Cloud database | Neon PostgreSQL | Managed database |
| Cloud storage | Neon Object Storage | Private document storage |
| Containerization | Docker | Application packaging |
| Local services | Docker Compose | Local PostgreSQL |
| Cloud deployment | Render | Web application hosting |
| Version control | Git and GitHub | Source-code management |

## 5. System Architecture

The application is implemented as **one Flask web service containing five workflow modules**. These modules are not separate microservices.

### Architecture Diagram

```mermaid
flowchart TB
    U[Recruiter / User]
    UI[Web Interface<br/>HTML, CSS, JavaScript]
    APP[Flask Application<br/>Docker Container on Render]

    subgraph WF[Five Workflow Modules]
        A[1. Ingestion]
        B[2. Extraction]
        C[3. Matching]
        D[4. Validation and Storage]
        E[5. Delivery and Analytics]
    end

    DB[(Neon PostgreSQL)]
    S3[(Neon Private Object Storage)]

    U --> UI
    UI -->|HTTPS / REST API| APP
    APP --> A
    A --> B
    B --> C
    C --> D
    D -->|Document files| S3
    D -->|Structured records| DB
    D --> E
    E --> APP
    APP -->|JSON response| UI
    UI --> U
```

### Architecture Explanation

**1. Presentation Layer**

The frontend provides the recruiter with an interface to upload documents, review extracted skills, and view matching results.

**2. Application Layer**

The Flask application handles HTTP requests, validates inputs, coordinates workflow modules, and returns JSON responses.

**3. Processing Layer**

Five internal modules perform ingestion, extraction, matching, validation/storage, and result delivery.

**4. Database Layer**

Neon PostgreSQL stores job details, resume metadata, and matching results.

**5. Object Storage Layer**

Neon private object storage stores the uploaded resume and job-description files.

**6. Deployment Layer**

The Flask application is packaged in a Docker image and deployed as a web service on Render.

## 6. Five-Stage Workflow Pipeline

The application processes documents through five sequential stages.

```mermaid
flowchart TD
    START([Start])
    A[Stage 1: Ingestion]
    B[Stage 2: Extraction]
    C[Stage 3: Matching]
    D[Stage 4: Validation and Storage]
    E[Stage 5: Delivery and Analytics]
    END([Results Displayed])

    START --> A
    A -->|Validated PDF / DOCX| B
    B -->|Extracted text and skills| C
    C -->|Match percentage and skill comparison| D
    D -->|Stored files and database records| E
    E --> END
```

### Stage 1 — Ingestion

- Accepts a job description and candidate resume.
- Supports PDF and DOCX formats.
- Checks file extensions and document content.
- Rejects unsupported file types.
- Enforces a 5 MB limit per document.
- Validates required inputs.

### Stage 2 — Extraction

- Extracts text from PDF files using PyMuPDF.
- Extracts text from DOCX files using python-docx.
- Identifies known technical skills using pattern matching.
- Extracts potential required skills from job descriptions.
- Allows the recruiter to review and edit extracted requirements.

### Stage 3 — Matching

- Compares candidate skills with required job skills.
- Identifies matched skills.
- Identifies missing skills.
- Calculates the matching percentage.

### Stage 4 — Validation and Storage

- Validates processing results.
- Stores uploaded documents in private object storage.
- Saves job information in PostgreSQL.
- Saves resume metadata in PostgreSQL.
- Saves matching results and associated skill information.
- Uses a database transaction for related workflow records.

### Stage 5 — Delivery and Analytics

- Returns the matching percentage.
- Displays matched skills.
- Displays missing skills.
- Returns the associated job, resume, and match-result identifiers.
- Presents the results in the web interface.

## 7. Resume Matching Algorithm

The application uses a transparent skill-based matching formula.

### Matching Formula

\[
\text{Match Percentage} =
\frac{\text{Matched Required Skills}}
{\text{Total Required Skills}}
\times 100
\]

### Example

Suppose a job description requires:

- Python
- SQL
- Flask
- Docker
- JavaScript

The candidate possesses:

- Python
- SQL
- Flask

Therefore:

- Total required skills = 5
- Matched required skills = 3
- Missing skills = 2

\[
\text{Match Percentage} = \frac{3}{5}\times100=60\%
\]

**Result: 60% match**

The application also displays the matched and missing skills separately.

The current implementation uses a predefined skills dictionary and pattern matching. It does not use an advanced AI model or machine-learning ranking system.

## 8. Database Design

The application uses PostgreSQL through SQLAlchemy.

### Main Database Tables

| Table | Purpose |
|---|---|
| `jobs` | Stores job titles, company details, required skills and job-description metadata |
| `resumes` | Stores resume metadata, detected skills and storage references |
| `match_results` | Stores matching percentages, matched skills and missing skills |

### Entity Relationship Diagram

```mermaid
erDiagram
    JOBS ||--o{ MATCH_RESULTS : has
    RESUMES ||--o{ MATCH_RESULTS : receives

    JOBS {
        integer id PK
        string title
        string company
        json required_skills
        string job_description_filename
        string job_description_storage_key
        datetime created_at
    }

    RESUMES {
        integer id PK
        string original_filename
        string file_type
        integer file_size
        string storage_key
        json detected_skills
        datetime created_at
    }

    MATCH_RESULTS {
        integer id PK
        integer resume_id FK
        integer job_id FK
        float match_percentage
        json matched_skills
        json missing_skills
        datetime created_at
    }
```

The uploaded documents are stored separately in object storage. The database keeps their metadata and storage keys.

## 9. Cloud Infrastructure

### Cloud Services Used

| Service | Provider | Responsibility |
|---|---|---|
| Application hosting | Render | Runs the Flask Docker container |
| Managed database | Neon | Hosts PostgreSQL |
| Object storage | Neon | Stores uploaded documents privately |
| Source-code hosting | GitHub | Stores project source code |

### Cloud Request Flow

```mermaid
flowchart LR
    B[Recruiter Browser]
    R[Render<br/>Flask + Docker]
    N[(Neon PostgreSQL)]
    O[(Neon Private Object Storage)]

    B -->|HTTPS Request| R
    R -->|TLS Database Connection| N
    R -->|HTTPS S3-Compatible API| O
    R -->|JSON Response| B
```

### Cloud Computing Concepts Demonstrated

- **Compute:** Flask application running in a cloud-hosted Docker container.
- **Storage:** Uploaded documents stored in private cloud object storage.
- **Database:** Managed PostgreSQL database.
- **Networking:** HTTPS requests, REST API communication, and secure database connectivity.
- **Containerization:** Docker packages the application and dependencies.
- **Security:** Environment variables, private object storage, file validation, and TLS connections.
- **Deployment:** GitHub source code deployed through Render.

## 10. REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the web application |
| GET | `/api/v1/health` | Health-check endpoint |
| POST | `/api/v1/workflow/preview` | Extracts skills from an uploaded job description |
| POST | `/api/v1/workflow/run` | Processes the job description and candidate resume |

### Workflow Preview

The preview endpoint accepts a job description and returns extracted skills for recruiter review.

### Workflow Run

The workflow endpoint accepts:

- Job-description document
- Candidate resume
- Job title
- Company name
- Required skills

It returns the matching percentage, matched skills, missing skills, and database record identifiers.

## 11. Security and Validation

The application implements several basic security controls:

- PDF and DOCX file validation.
- Maximum file size of 5 MB per document.
- Empty document validation.
- Environment variables for sensitive configuration.
- `.env` excluded from Git.
- Private object storage for uploaded documents.
- HTTPS communication with cloud services.
- TLS-enabled database connection.
- Production configuration requiring a secret key.
- Docker container runs as a non-root application user.

**Privacy note:** Use synthetic resumes for demonstrations and development. Avoid uploading real personal documents to public repositories or test environments.

## 12. Project Folder Structure

```text
Resume_Screener_Project/
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── config.py
│   ├── file_validator.py
│   ├── matching.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── models.py
│   │   ├── init_db.py
│   │   ├── resume_repository.py
│   │   └── workflow_repository.py
│   │
│   ├── routes/
│   │
│   ├── storage/
│   │   ├── local_storage.py
│   │   ├── s3_storage.py
│   │   └── storage_service.py
│   │
│   ├── workflow/
│   │   ├── ingestion.py
│   │   ├── extraction.py
│   │   ├── matching_station.py
│   │   ├── storage_station.py
│   │   ├── delivery_station.py
│   │   └── orchestrator.py
│   │
│   ├── templates/
│   │   └── index.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── script.js
│
├── migrations/
├── tests/
├── .dockerignore
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

*This is a representative structure; retain the actual filenames and folders in the repository if they differ.*

## 13. Screenshots and Application Demonstration

The following screenshots demonstrate the application's document processing, resume screening, validation, cloud deployment, and database integration.

### 13.1 Job Description Skill Extraction

Demonstrates the extraction of technical skills from an uploaded job description.

![Job Description Skill Extraction](docs/screenshots/extract_job_skills.png)

### 13.2 Resume Screening Result

Demonstrates the candidate-job matching result, including the matching percentage and matched/missing skills.

![Resume Screening Result](docs/screenshots/screening_result.png)

### 13.3 Missing File Validation

Demonstrates input validation when a required document is not provided.

![Missing File Validation](docs/screenshots/missing_file.png)

### 13.4 Live Application on Render

Demonstrates the deployed application running on Render.

![Render Deployed Application](docs/screenshots/render_deployed_dashboard.png)

### 13.5 Neon Cloud Project

Demonstrates the Neon cloud project configured for PostgreSQL and private object storage.

![Neon Cloud Project](docs/screenshots/neon_project.png)

### 13.6 Neon SQL Database Verification

Demonstrates database verification using SQL queries and the stored job, resume, and matching-result records.

![Neon SQL Verification](docs/screenshots/neon_sql.png)


## 14. Testing and Verification

The project includes automated tests and manual integration checks.

### Automated Testing

Run:

```bash
python -m pytest -v
```

The project test suite has passed **83 tests** during the development and cloud-integration verification.

### Manual Verification

The following scenarios were tested:

- Successful PDF and DOCX uploads.
- Unsupported file-type rejection.
- File-size limit enforcement.
- Missing document validation.
- Empty required-skills validation.
- 100% matching scenario.
- Partial matching scenario.
- 0% matching scenario.
- Database record creation.
- Cloud object upload and deletion.
- Live application health check.
- Live workflow execution.

### Cloud Database Verification

The database was checked using:

```sql
SELECT
    (SELECT COUNT(*) FROM jobs) AS total_jobs,
    (SELECT COUNT(*) FROM resumes) AS total_resumes,
    (SELECT COUNT(*) FROM match_results) AS total_match_results;
```

A verified test run returned:

| Record Type | Count |
|---|---:|
| Jobs | 4 |
| Resumes | 4 |
| Match Results | 4 |

These are development/test records, not production usage statistics.

## 15. Local Setup and Execution

### Prerequisites

- Python 3.11
- Git
- Docker Desktop
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/komal-gif/Automated-Resume-Screener-Career-Matcher-Project.git
```

```bash
cd Automated-Resume-Screener-Career-Matcher-Project
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a local `.env` file using the project's environment-variable template.

Configure the local database and storage settings. Do not commit `.env` or share its contents.

### Step 5: Start PostgreSQL

```bash
docker compose up -d
```

### Step 6: Initialize the Database

```bash
python -m app.database.init_db
```

### Step 7: Start the Application

```bash
python -m app.app
```

Open:

`http://127.0.0.1:5000/`

### Step 8: Run Tests

```bash
python -m pytest -v
```

## 16. Docker Deployment

Build the Docker image:

```bash
docker build -t resume-screener:local .
```

Run the container with the required environment variables configured:

```bash
docker run --env-file .env -p 10000:10000 resume-screener:local
```

The Docker container runs the Flask application using Gunicorn.

## 17. Live Cloud Deployment

The application is deployed using:

- **Render:** Web application hosting.
- **Neon:** Managed PostgreSQL database.
- **Neon Object Storage:** Private uploaded-document storage.
- **GitHub:** Source-code repository and deployment integration.

The Render service is configured to deploy from the project's GitHub repository.

The cloud application uses environment variables for its production configuration. Cloud credentials must never be committed to GitHub.

**Deployment URL:** [Insert your Render service URL here]

## 18. Current Limitations

The current implementation has the following limitations:

1. Skill extraction uses a predefined dictionary and pattern matching.
2. Scanned PDFs requiring OCR are not supported.
3. The application does not currently use advanced NLP or machine-learning models.
4. Workflow execution is synchronous.
5. The five workflow stations are modules within a single Flask service.
6. The application does not currently implement a distributed task queue.
7. The matching percentage is based on required skills, not a complete assessment of candidate suitability.

## 19. Future Enhancements

Possible future improvements include:

- Advanced NLP-based skill extraction.
- OCR support for scanned documents.
- Semantic skill matching and synonym detection.
- Candidate ranking across multiple resumes.
- Recruiter dashboards and analytics.
- Authentication and role-based access control.
- Background task processing for large workloads.
- Resume retention and deletion management.
- More comprehensive monitoring and audit logging.

## 20. Learning Outcomes

This project demonstrates practical application of:

- Cloud computing architecture.
- Flask web application development.
- REST API design.
- PostgreSQL database integration.
- Object storage integration.
- Docker containerization.
- Environment-based configuration.
- Secure cloud connectivity.
- Git and GitHub version control.
- Cloud deployment and testing.

## 21. Conclusion

The Automated Resume Screener & Career Matcher demonstrates how a web application can combine document processing, skill-based matching, relational database storage, private object storage, containerization, and cloud deployment.

It provides a working foundation for automated resume screening while demonstrating important cloud computing concepts through an integrated application.

---

## Project Repository

**GitHub:**  
https://github.com/komal-gif/Automated-Resume-Screener-Career-Matcher-Project

**Project Type:** Cloud Computing PBL  
**Backend:** Flask  
**Database:** PostgreSQL  
**Storage:** Neon Object Storage  
**Containerization:** Docker  
**Deployment:** Render