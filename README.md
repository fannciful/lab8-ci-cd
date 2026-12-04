# Lab 8 — CI/CD Pipeline

1. Start Docker Desktop. Run `docker build -t my-jenkins .` and `docker run -d -p 8080:8080 -p 50000:50000 -v jenkins_home:/var/jenkins_home --name jenkins my-jenkins`.
2. Get the initial password: `docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword`. Open http://localhost:8080 and finish setup.
3. Push this directory to a public GitHub repository on branch main (no secrets).
4. New Item > Pipeline > Pipeline script from SCM > Git > repository URL > branch */main > Script Path Jenkinsfile. Save and Build Now.
5. Open Stage View, Console Output and Allure Report. Run twice for history. Poll SCM is configured in Jenkinsfile every two minutes.
6. If HTML Publisher blocks Allure scripts, download the archived report and run `python3 -m http.server 8000 --directory allure-report` after extracting it, or use the native Allure plugin configured with the installed CLI.

The Docker image includes Chromium and matching driver for headless execution. Internet access is needed for dependencies and the demo website. No deployment is required by this assignment.
Poll SCM verification
