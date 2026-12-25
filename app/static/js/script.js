
const workflowForm = document.getElementById("workflow-form");
const resumeInput = document.getElementById("resume");
const skillsInput = document.getElementById("required-skills");
const analyzeButton = document.getElementById("analyze-button");
const workflowStatus = document.getElementById("workflow-status");
const resultsContainer = document.getElementById("results");

workflowForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const resumeFile = resumeInput.files[0];
    const skillsText = skillsInput.value.trim();

    if (!resumeFile) {
        workflowStatus.textContent = "Please select a resume.";
        return;
    }

    if (!skillsText) {
        workflowStatus.textContent = "Please enter the required skills.";
        return;
    }

    const requiredSkills = skillsText
        .split(",")
        .map(skill => skill.trim())
        .filter(skill => skill.length > 0);

    const formData = new FormData();

    formData.append("resume", resumeFile);
    formData.append("required_skills", JSON.stringify(requiredSkills));

    analyzeButton.disabled = true;
    workflowStatus.textContent = "Processing resume...";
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

        workflowStatus.textContent = "Workflow completed successfully.";

        const heading = document.createElement("h3");
        heading.textContent = `Match Percentage: ${data.match_percentage}%`;

        const matched = document.createElement("p");
        matched.textContent =
            "Matched Skills: " + data.matched_skills.join(", ");

        const missing = document.createElement("p");
        missing.textContent =
            "Missing Skills: " + data.missing_skills.join(", ");

        const resumeId = document.createElement("p");
        resumeId.textContent = "Resume ID: " + data.resume_id;

        resultsContainer.append(
            heading,
            matched,
            missing,
            resumeId
        );

    } catch (error) {
        workflowStatus.textContent = "Error: " + error.message;
    } finally {
        analyzeButton.disabled = false;
    }
});
