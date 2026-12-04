pipeline {
    agent any
    options { skipDefaultCheckout(true); disableConcurrentBuilds() }
    triggers { pollSCM('H/2 * * * *') }
    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }
        stage('Lint') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install pylint'
                sh '.venv/bin/pylint --disable=C,R --fail-under=8 features/steps/ pages/'
            }
        }
        stage('Install') {
            steps { sh '.venv/bin/pip install -r requirements.txt' }
        }
        stage('Test') {
            steps {
                catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                    sh '.venv/bin/behave -f pretty -f allure_behave.formatter:AllureFormatter -o allure-results'
                }
            }
        }
    }
    post {
        always {
            script {
                sh 'mkdir -p allure-results'
                copyHistory()
                sh 'allure generate allure-results --clean -o allure-report'
                sh 'mkdir -p "$JENKINS_HOME/allure-history/$JOB_NAME"; if [ -d allure-report/history ]; then cp -R allure-report/history/. "$JENKINS_HOME/allure-history/$JOB_NAME/"; fi'
                archiveArtifacts artifacts: 'allure-results/**,allure-report/**', allowEmptyArchive: true
                publishHTML(target: [reportDir: 'allure-report', reportFiles: 'index.html', reportName: 'Allure Report', keepAll: true, alwaysLinkToLastBuild: true, allowMissing: false])
            }
        }
        failure { echo 'Pipeline failed: inspect Console Output.' }
    }
}
def copyHistory() {
    // Persist Allure history outside the workspace, separately for each job.
    sh '''
        HISTORY="$JENKINS_HOME/allure-history/$JOB_NAME"
        if [ -d "$HISTORY" ]; then
            mkdir -p allure-results/history
            cp -R "$HISTORY/." allure-results/history/
        fi
    '''
    // History is saved after report generation in the post block below.
}
