pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Set Up Python') {
            steps {
                bat 'python -m venv venv'
                bat 'venv\\Scripts\\python -m pip install --upgrade pip'
                bat 'venv\\Scripts\\pip install -r requirements.txt'
            }
        }

        stage('Run API Tests') {
            steps {
                bat 'venv\\Scripts\\pytest -v --alluredir=reports/allure-results'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/allure-results/**', allowEmptyArchive: true
        }
        success {
            echo 'Pipeline executed successfully. API automation tests passed.'
        }
        failure {
            echo 'Pipeline failed. Check test execution logs and reports.'
        }
    }
}
