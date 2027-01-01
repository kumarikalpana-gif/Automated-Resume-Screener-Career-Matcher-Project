
const workflowForm = document.getElementById("workflow-form");

const jobDescriptionInput = document.getElementById("job-description");
const resumeInput = document.getElementById("resume");
const jobTitleInput = document.getElementById("job-title");
const companyInput = document.getElementById("company");
const skillsInput = document.getElementById("required-skills");

const previewButton = document.getElementById("preview-button");
const analyzeButton = document.getElementById("analyze-button");

const workflowStatus = document.getElementById("workflow-status");
const resultsContainer = document.getElementById("results");


// STEP 1: Preview the job description and extract skills.

previewButton.addEventListener("click", async function () {
    const jobDescriptionFile = jobDescriptionInput.files[0];

    if (!jobDescriptionFile) {
        workflowStatus.textContent = "Please select a job description.";
        return;
    }

    const formData = new FormData();
    formData.append("job_description", jobDescriptionFile);

    previewButton.disabled = true;
    workflowStatus.textContent = "Extracting job description skills...";
    resultsContainer.textContent = "";

    try {
        const response = await fetch("/api/v1/workflow/preview", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Job description preview failed.");
        }

        skillsInput.value = data.extracted_skills.join(", ");

        workflowStatus.textContent =
            "Job description processed. Review and edit the extracted skills before analysis.";

    } catch (error) {
        workflowStatus.textContent = "Error: " + error.message;
    } finally {
        previewButton.disabled = false;
    }
});


// STEP 2: Submit the job description and resume for matching.

workflowForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const jobDescriptionFile = jobDescriptionInput.files[0];
    const resumeFile = resumeInput.files[0];
    const jobTitle = jobTitleInput.value.trim();
    const company = companyInput.value.trim();
    const skillsText = skillsInput.value.trim();

    if (!jobDescriptionFile || !resumeFile) {
        workflowStatus.textContent =
            "Please select both the job description and candidate resume.";
        return;
    }

    if (!jobTitle || !company || !skillsText) {
        workflowStatus.textContent =
            "Please enter the job title, company, and required skills.";
        return;
    }

    const requiredSkills = skillsText
        .split(",")
        .map(skill => skill.trim())
        .filter(skill => skill.length > 0);

    if (requiredSkills.length === 0) {
        workflowStatus.textContent = "Please enter at least one required skill.";
        return;
    }

    const formData = new FormData();

    formData.append("job_description", jobDescriptionFile);
    formData.append("resume", resumeFile);
    formData.append("job_title", jobTitle);
    formData.append("company", company);
    formData.append("required_skills", JSON.stringify(requiredSkills));

    analyzeButton.disabled = true;
    workflowStatus.textContent = "Processing both documents and calculating the match...";
    resultsContainer.textContent = "";

    try {
        const response = await fetch("/api/v1/workflow/run", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Workflow failed.");
        }

        workflowStatus.textContent =
            "Workflow completed successfully.";

        const heading = document.createElement("h3");
        heading.textContent =
            `Match Percentage: ${data.match_percentage}%`;

        const matched = document.createElement("p");
        matched.textContent =
            "Matched Skills: " + data.matched_skills.join(", ");

        const missing = document.createElement("p");
        missing.textContent =
            "Missing Skills: " + data.missing_skills.join(", ");

        const jobId = document.createElement("p");
        jobId.textContent = "Job ID: " + data.job_id;

        const resumeId = document.createElement("p");
        resumeId.textContent = "Resume ID: " + data.resume_id;

        const matchId = document.createElement("p");
        matchId.textContent =
            "Match Result ID: " + data.match_result_id;

        resultsContainer.append(
            heading,
            matched,
            missing,
            jobId,
            resumeId,
            matchId
        );

    } catch (error) {
        workflowStatus.textContent = "Error: " + error.message;
    } finally {
        analyzeButton.disabled = false;
    }
});
