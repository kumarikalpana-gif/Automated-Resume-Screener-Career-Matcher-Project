# Automated Resume Screener & Career Matcher

### Cloud Computing Project-Based Learning (PBL)

**A Cloud-Based Resume Screening and Career Matching System**

\<p align="center">   \<a href="[https://automated-resume-screener-career-matcher.onrender.com](https://automated-resume-screener-career-matcher.onrender.com)">     \<strong>🚀 LIVE DEMO — OPEN APPLICATION\</strong>   \</a>   |   \<a href="[https://github.com/kumarikalpana-gif/Automated-Resume-Screener-Career-Matcher-Project](https://github.com/kumarikalpana-gif/Automated-Resume-Screener-Career-Matcher-Project)">     \<strong>📂 GITHUB REPOSITORY\</strong>   \</a> \</p>

---

## 1. Project Overview

The Automated Resume Screener & Career Matcher is a cloud-based web application that automates the initial screening of candidate resumes against job descriptions.

Recruiters upload a job description and a candidate resume in PDF or DOCX format. The application extracts document text, identifies technical skills, compares candidate skills with job requirements, calculates a matching percentage, and stores the documents and screening results using cloud infrastructure.

The application is developed using Python and Flask, uses PostgreSQL for structured data, Neon Object Storage for document storage, Docker for containerization, and Render for cloud deployment.

## 2. Problem Statement

Traditional resume screening involves manually reading resumes and comparing candidate qualifications with job requirements.

This process can be time-consuming and inconsistent.

The proposed system provides a structured workflow that:

- Processes job descriptions and resumes.
- Extracts technical skills.
- Compares candidate skills against job requirements.
- Calculates a matching percentage.
- Identifies matched and missing skills.
- Stores screening records in a cloud database.
- Stores uploaded documents in private cloud storage.

## 3. Project Objectives

1. Develop a cloud-deployed resume screening application.
2. Support PDF and DOCX document uploads.
3. Extract text from resumes and job descriptions.
4. Identify predefined technical skills.
5. Implement a transparent skill-matching algorithm.
6. Display matching percentage and missing skills.
7. Integrate PostgreSQL and cloud object storage.
8. Containerize the application using Docker.
9. Deploy the application on a cloud platform.
10. Demonstrate cloud computing architecture and workflow integration.

---

## 4. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | HTML | Application structure |
| Styling | CSS | User interface design |
| Client-side logic | JavaScript | Uploads and API communication |
| Backend | Python 3.11 | Application logic |
| Web framework | Flask | Web server and REST API |
| PDF extraction | PyMuPDF | Extract PDF text |
| DOCX extraction | python-docx | Extract Word document text |
| Skill extraction | Python regex and predefined dictionary | Identify technical skills |
| ORM | SQLAlchemy | Database interaction |
| Database | PostgreSQL | Structured data |
| Cloud database | Neon | Managed PostgreSQL |
| Cloud storage | Neon Object Storage | Private document storage |
| Containerization | Docker | Application packaging |
| Local orchestration | Docker Compose | Local PostgreSQL service |
| Cloud hosting | Render | Application deployment |
| Version control | Git | Source-code management |
| Repository | GitHub | Code hosting |

---

# 5. System Architecture

The application follows a modular architecture consisting of a presentation layer, Flask application layer, five internal workflow stations, database layer, and cloud object-storage layer.

The five stations are modules inside one Flask application. They are not independently deployed microservices.

## 5.1 High-Level Architecture Diagram

```mermaid
flowchart TB
    USER[Recruiter / User]

    subgraph PRESENTATION[Presentation Layer]
        UI[Web Interface<br/>HTML CSS JavaScript]
    end

    subgraph CLOUD_APP[Application Layer - Render]
        FLASK[Flask Application<br/>Docker Container]

        subgraph WORKFLOW[Five Workflow Stations]
            S1[Station 1<br/>Ingestion]
            S2[Station 2<br/>Extraction]
            S3[Station 3<br/>Matching]
            S4[Station 4<br/>Validation and Storage]
            S5[Station 5<br/>Delivery and Analytics]
        end
    end

    subgraph CLOUD_DATA[Cloud Data Layer - Neon]
        DB[(PostgreSQL Database)]
        STORAGE[(Private Object Storage)]
    end

    USER --> UI
    UI -->|HTTPS / REST API| FLASK
    FLASK --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> DB
    S4 --> STORAGE
    S4 --> S5
    S5 --> FLASK
    FLASK -->|JSON Response| UI
```

## 5.2 Architecture Components

### Presentation Layer

The presentation layer provides the recruiter-facing interface.

Responsibilities:

- Upload job descriptions.
- Upload candidate resumes.
- Review extracted skills.
- Submit screening requests.
- View matching results.

### Application Layer

The Flask application handles:

- HTTP requests.
- REST API endpoints.
- File validation.
- Workflow orchestration.
- Error handling.
- Database and storage integration.

### Processing Layer

The processing layer contains five workflow stations. Each station performs a specific responsibility in the document-screening process.

### Database Layer

Neon PostgreSQL stores:

- Job information.
- Resume metadata.
- Detected skills.
- Matching percentages.
- Matched and missing skills.

### Object Storage Layer

Neon private object storage stores uploaded resume and job-description files.

The database stores the corresponding storage keys rather than the document contents.

### Deployment Layer

The application runs in a Docker container deployed through Render.

The application communicates with Neon using secure network connections.

---

# 6. Five Workflow Stations

The central feature of this project is its five-stage workflow architecture.

Each station has a separate responsibility and passes its output to the next station.

## Station 1 — Ingestion Station

<details>
<summary>Station responsibilities and processing</summary>

**Purpose:** Accept and validate uploaded documents.

**Input:**
- Job description PDF/DOCX.
- Candidate resume PDF/DOCX.

**Processing:**
1. Receive uploaded files.
2. Check whether required files are present.
3. Validate file extensions.
4. Validate file content.
5. Check that documents are not empty.
6. Enforce the 5 MB size limit per document.
7. Prepare validated document data for extraction.

**Output:**
- Validated document bytes.
- File type.
- File size.
- Processing status.

**Relevant module:** `app/workflow/ingestion.py`

</details>

## Station 2 — Extraction Station

<details>
<summary>Station responsibilities and processing</summary>

**Purpose:** Extract document text and identify technical skills.

**Input:**
- Validated job description.
- Validated candidate resume.

**Processing:**
1. Read PDF documents using PyMuPDF.
2. Read DOCX documents using python-docx.
3. Extract document text.
4. Identify predefined technical skills.
5. Extract potential required skills from the job description.
6. Prepare detected resume skills.

**Output:**
- Extracted job-description text.
- Extracted resume text.
- Identified job skills.
- Identified candidate skills.

**Relevant modules:**
- `app/workflow/extraction.py`
- `app/skill_extractor.py`
- `app/resume_parser.py`

**Important:** The current implementation uses a predefined skills dictionary and pattern matching. It does not use advanced AI-based NLP or OCR.

</details>

## Station 3 — Matching Station

<details>
<summary>Station responsibilities and processing</summary>

**Purpose:** Compare candidate skills with job requirements.

**Input:**
- Required job skills.
- Candidate detected skills.

**Processing:**
1. Normalize skill names.
2. Compare candidate skills with required skills.
3. Identify matched skills.
4. Identify missing skills.
5. Calculate the matching percentage.

**Matching formula:**

\[
\text{Match Percentage} =
\frac{\text{Matched Required Skills}}
{\text{Total Required Skills}}\times100
\]

**Output:**
- Matching percentage.
- Matched skills.
- Missing skills.

**Relevant module:** `app/workflow/matching_station.py`

</details>

## Station 4 — Validation and Storage Station

<details>
<summary>Station responsibilities and processing</summary>

**Purpose:** Validate processing results and persist application data.

**Input:**
- Job information.
- Candidate resume metadata.
- Matching results.
- Uploaded document bytes.

**Processing:**
1. Validate the workflow result.
2. Generate storage keys.
3. Upload resume to private object storage.
4. Upload job description to private object storage.
5. Save job information in PostgreSQL.
6. Save resume metadata in PostgreSQL.
7. Save match results in PostgreSQL.
8. Handle database failures and clean up uploaded objects where possible.

**Output:**
- Job ID.
- Resume ID.
- Match result ID.
- Document storage keys.
- Persisted screening records.

**Relevant modules:**
- `app/workflow/storage_station.py`
- `app/storage/storage_service.py`
- `app/storage/s3_storage.py`
- `app/database/workflow_repository.py`

</details>

## Station 5 — Delivery and Analytics Station

<details>
<summary>Station responsibilities and processing</summary>

**Purpose:** Deliver screening results to the frontend.

**Input:**
- Matching result.
- Database record identifiers.
- Workflow status.

**Processing:**
1. Prepare the final result.
2. Confirm successful workflow completion.
3. Prepare response data.
4. Return a JSON response to the frontend.

**Output:**
- Match percentage.
- Matched skills.
- Missing skills.
- Job ID.
- Resume ID.
- Match result ID.
- Workflow status.

**Relevant module:** `app/workflow/delivery_station.py`

</details>

---

# 7. Complete Workflow Pipeline

## 7.1 Main Processing Flowchart

```mermaid
flowchart TD
    START([Recruiter Opens Application])

    JD[Upload Job Description]
    RES[Upload Candidate Resume]

    CHECK{Both Documents Valid?}

    ING[Station 1: Ingestion]
    EXT[Station 2: Extraction]
    REVIEW[Recruiter Reviews Extracted Job Skills]
    MATCH[Station 3: Matching]
    STORE[Station 4: Validation and Storage]
    DB[(Save Records in PostgreSQL)]
    OBJ[(Upload Documents to Private Object Storage)]
    DEL[Station 5: Delivery]
    RESULT[Display Screening Results]

    ERROR[Return Validation Error]
    END([Workflow Completed])

    START --> JD
    START --> RES
    JD --> CHECK
    RES --> CHECK

    CHECK -->|No| ERROR
    CHECK -->|Yes| ING

    ING --> EXT
    EXT --> REVIEW
    REVIEW --> MATCH
    MATCH --> STORE

    STORE --> DB
    STORE --> OBJ

    DB --> DEL
    OBJ --> DEL
    DEL --> RESULT
    RESULT --> END
```

## 7.2 Document Preview Workflow

Before final screening, the recruiter can preview the skills extracted from a job description.

```mermaid
flowchart TD
    A([Upload Job Description])
    B[Validate File]
    C[Extract Document Text]
    D[Identify Known Technical Skills]
    E[Return Extracted Skills]
    F[Recruiter Reviews and Edits Skills]
    G([Skills Ready for Matching])

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

The preview endpoint is:

`POST /api/v1/workflow/preview`

The preview operation does not persist the job or resume records.

## 7.3 Matching Logic Flowchart

```mermaid
flowchart TD
    A([Receive Required Skills])
    B[Receive Candidate Skills]
    C[Normalize Skill Names]
    D[Compare Both Skill Sets]
    E[Identify Matched Skills]
    F[Identify Missing Skills]
    G[Count Total Required Skills]
    H[Calculate Matching Percentage]
    I([Return Matching Results])

    A --> C
    B --> C
    C --> D
    D --> E
    D --> F
    E --> G
    F --> G
    G --> H
    H --> I
```

## 7.4 Error Handling Flowchart

```mermaid
flowchart TD
    A([Document Upload])
    B{Required File Present?}
    C{PDF or DOCX?}
    D{Within 5 MB?}
    E{Valid Document Content?}
    F[Continue Processing]
    X[Return Appropriate Error]

    A --> B
    B -->|No| X
    B -->|Yes| C
    C -->|No| X
    C -->|Yes| D
    D -->|No| X
    D -->|Yes| E
    E -->|No| X
    E -->|Yes| F
```

---

# 8. Resume Matching Algorithm

The system uses skill-based comparison.

### Example Job Requirements

```text
Python
SQL
Flask
Docker
JavaScript
```

### Example Candidate Skills

```text
Python
SQL
Flask
HTML
CSS
```

### Comparison

| Required Skill | Candidate Has Skill? |
|---|---|
| Python | Yes |
| SQL | Yes |
| Flask | Yes |
| Docker | No |
| JavaScript | No |

### Final Result

| Metric | Value |
|---|---:|
| Total required skills | 5 |
| Matched skills | 3 |
| Missing skills | 2 |
| Match percentage | 60% |

The matching percentage is based on required skills only. Additional candidate skills do not increase the score.

---

# 9. Database Architecture

The project uses Neon PostgreSQL with SQLAlchemy.

## 9.1 Database Tables

| Table | Description |
|---|---|
| `jobs` | Job title, company, required skills, and job-description metadata |
| `resumes` | Original filename, file type, size, storage key, and detected skills |
| `match_results` | Job/resume relationships, match percentage, matched and missing skills |

## 9.2 Entity Relationship Diagram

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
        string job_description_file_type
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
        integer job_id FK
        integer resume_id FK
        float match_percentage
        json matched_skills
        json missing_skills
        datetime created_at
    }
```

## 9.3 Data Storage Flow

```mermaid
flowchart LR
    A[Flask Application]
    B[Resume and Job Description]
    C[(Neon Object Storage)]
    D[Metadata and Storage Keys]
    E[(Neon PostgreSQL)]

    A --> B
    B --> C
    A --> D
    D --> E
```

Documents are stored in private object storage. PostgreSQL stores document metadata and references, along with the screening records.

---

# 10. Cloud Deployment Architecture

The application uses three main cloud components.

| Component | Service | Role |
|---|---|---|
| Compute | Render | Runs Dockerized Flask application |
| Database | Neon PostgreSQL | Stores structured application records |
| Storage | Neon Object Storage | Stores uploaded documents |

## 10.1 Deployment Diagram

```mermaid
flowchart TB
    USER[Recruiter Browser]

    subgraph GITHUB[Source Control]
        REPO[GitHub Repository]
    end

    subgraph RENDER[Render Cloud]
        DOCKER[Docker Container]
        FLASK[Gunicorn + Flask Application]
        DOCKER --> FLASK
    end

    subgraph NEON[Neon Cloud]
        PG[(PostgreSQL)]
        S3[(Private Object Storage)]
    end

    USER -->|HTTPS| FLASK
    REPO -->|Deployment Integration| DOCKER
    FLASK -->|TLS Database Connection| PG
    FLASK -->|HTTPS S3-Compatible API| S3
    FLASK -->|JSON Response| USER
```

## 10.2 Networking

- Browser to Flask: HTTPS.
- Flask to Neon PostgreSQL: TLS-enabled database connection.
- Flask to Neon Object Storage: HTTPS S3-compatible API.
- GitHub to Render: secure deployment integration.

## 10.3 Containerization

Docker packages the application and Python dependencies into a container image.

Docker Compose is used for the local PostgreSQL development service.

The cloud deployment runs the Flask application using Gunicorn.

## 10.4 Live Application

The Automated Resume Screener & Career Matcher is deployed on Render.

**Live Application:**  
https://automated-resume-screener-career-matcher.onrender.com

**Deployment Platform:** Render  
**Containerization:** Docker  
**Backend:** Flask + Gunicorn  
**Database:** Neon PostgreSQL  
**Object Storage:** Neon Object Storage

Click the link below to access the deployed application:

[🚀 Open Automated Resume Screener & Career Matcher](https://automated-resume-screener-career-matcher.onrender.com)

*Note: The free Render service may sleep after inactivity. Initial loading can take some time while the service starts.*

---

# 11. REST API Documentation

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Displays the application interface |
| GET | `/api/v1/health` | Checks application health |
| POST | `/api/v1/workflow/preview` | Previews extracted job skills |
| POST | `/api/v1/workflow/run` | Runs the complete screening workflow |

### Workflow Preview

Accepts a job description document and returns extracted skills for review.

### Workflow Run

Accepts the job description, candidate resume, job title, company, and reviewed required skills.

Returns:

- Job ID.
- Resume ID.
- Match result ID.
- Match percentage.
- Matched skills.
- Missing skills.
- Detected resume skills.
- Workflow status.

---

# 12. Screenshots and Application Demonstration

The following screenshots document the actual application and cloud infrastructure.

### 12.1 Job Description Skill Extraction

Shows technical skills extracted from an uploaded job description.

![Job Description Skill Extraction](docs/screenshots/extract_job_skills.png)

### 12.2 Resume Screening Result

Shows the matching percentage and matched/missing skills.

![Resume Screening Result](docs/screenshots/screening_result.png)

### 12.3 Missing File Validation

Demonstrates validation when a required document is missing.

![Missing File Validation](docs/screenshots/missing_file.png)

### 12.4 Live Render Deployment

Shows the application deployed on Render.

![Render Deployed Dashboard](docs/screenshots/render_deployed_dashboard.png)

### 12.5 Neon Cloud Project

Shows the Neon cloud project and its configured services.

![Neon Project](docs/screenshots/neon_project.png)

### 12.6 Neon SQL Verification

Shows the database query used to verify stored records.

![Neon SQL Verification](docs/screenshots/neon_sql.png)

---

# 13. Security and Validation

The application implements the following controls:

- PDF and DOCX file validation.
- 5 MB maximum size per document.
- Empty document checks.
- Environment-variable-based secrets.
- `.env` excluded from Git.
- Private object storage.
- TLS database connectivity.
- Production secret-key validation.
- Non-root Docker application user.

Synthetic documents should be used for development and demonstration.

Do not commit real personal resumes, API keys, passwords, or cloud credentials to GitHub.

---

# 14. Project Directory Structure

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
├── docs/
│   └── screenshots/
│       ├── extract_job_skills.png
│       ├── screening_result.png
│       ├── missing_file.png
│       ├── render_deployed_dashboard.png
│       ├── neon_project.png
│       └── neon_sql.png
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

*This is a representative structure. The actual repository may contain additional files.*

---

# 15. Installation and Local Execution

## Prerequisites

- Python 3.11
- Git
- Docker Desktop
- Visual Studio Code

### Step 1: Clone the Repository

```bash
git clone https://github.com/kumarikalpana-gif/Automated-Resume-Screener-Career-Matcher-Project.git
```

```bash
cd Automated-Resume-Screener-Career-Matcher-Project
```

### Step 2: Create Virtual Environment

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

### Step 4: Configure Environment

Create a local `.env` file using the project's environment-variable template.

Configure the local database and storage settings. Never commit this file.

### Step 5: Start PostgreSQL

```bash
docker compose up -d
```

### Step 6: Initialize Database

```bash
python -m app.database.init_db
```

### Step 7: Run Flask Application

```bash
python -m app.app
```

Open:

`http://127.0.0.1:5000/`

### Step 8: Execute Tests

```bash
python -m pytest -v
```

---

# 16. Testing and Quality Assurance

The application was tested using automated unit tests and manual integration tests.

### Automated Testing

The test suite achieved:

**83 passed tests**

Command:

```bash
python -m pytest -v
```

### Manual Test Scenarios

| Test Scenario | Expected Result |
|---|---|
| Valid PDF upload | Accepted |
| Valid DOCX upload | Accepted |
| Unsupported TXT upload | Rejected |
| Document above 5 MB | Rejected |
| Missing resume | Validation error |
| Missing job description | Validation error |
| Empty required skills | Validation error |
| All required skills matched | 100% |
| Half required skills matched | 50% |
| No required skills matched | 0% |
| Successful workflow | Database records saved |
| Successful cloud upload | Documents stored privately |

### Cloud Database Verification

SQL query:

```sql
SELECT
    (SELECT COUNT(*) FROM jobs) AS total_jobs,
    (SELECT COUNT(*) FROM resumes) AS total_resumes,
    (SELECT COUNT(*) FROM match_results) AS total_match_results;
```

Verified development/test result:

| Database Table | Records |
|---|---:|
| Jobs | 4 |
| Resumes | 4 |
| Match Results | 4 |

---

# 17. Current Limitations

1. Skill extraction uses predefined keywords and pattern matching.
2. Scanned PDFs requiring OCR are not supported.
3. Advanced NLP and machine-learning models are not implemented.
4. The workflow executes synchronously.
5. The five workflow stations are modules within one Flask service.
6. A distributed task queue is not implemented.
7. Matching percentage represents required-skill overlap, not a complete measure of candidate suitability.
8. Authentication and role-based recruiter access are not currently implemented.

---

# 18. Future Enhancements

- Advanced NLP-based skill extraction.
- OCR for scanned documents.
- Semantic matching and skill synonym detection.
- Candidate ranking across multiple resumes.
- Recruiter dashboard and analytics.
- User authentication and role-based access.
- Background job processing.
- Resume retention and deletion controls.
- Expanded monitoring and audit logging.

---

# 19. Learning Outcomes

This project demonstrates:

- Cloud computing architecture.
- Flask backend development.
- REST API communication.
- Document processing.
- PostgreSQL integration.
- Cloud object storage.
- Docker containerization.
- Environment-based configuration.
- Secure cloud connectivity.
- Cloud application deployment.
- Git and GitHub version control.
- Automated testing and integration testing.

---

# 20. Conclusion

The Automated Resume Screener & Career Matcher demonstrates an integrated cloud application that combines document ingestion, text extraction, skill-based matching, database management, object storage, containerization, and cloud deployment.

Its five-stage workflow provides a modular structure for processing job descriptions and candidate resumes.

The project demonstrates practical cloud computing concepts through a working application deployed using Render and Neon.

---

## Project Links

**Live Application:**  
https://automated-resume-screener-career-matcher.onrender.com

**GitHub Repository:**  
https://github.com/kumarikalpana-gif/Automated-Resume-Screener-Career-Matcher-Project

**Project Category:** Cloud Computing PBL  
**Backend:** Flask  
**Database:** Neon PostgreSQL  
**Object Storage:** Neon Object Storage  
**Containerization:** Docker  
**Deployment:** Render