pipeline {
    agent any 

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://gitlab.phonepe.com/iOS/crm_api_automation_pytest'
            }
        }

        stage('Setup Environment & Install Dependencies') {
            steps {
                // Combine venv creation and dependency install into one shell block
                // to manage the environment context better.
                sh '''#!/bin/bash
                echo "Setting up virtual environment and installing dependencies..."
                python3 -m venv venv
                . venv/bin/activate
                
                python -V
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Run tests') {
            steps {
                // CRITICAL FIX: Activate the virtual environment in the same shell
                // before running pytest so the correct pytest binary is used.
                sh '''#!/bin/bash
                . venv/bin/activate
                pytest -m sanity_crm_pn --junitxml=report.xml ${PYTEST_MARK:+-m $PYTEST_MARK}
                '''
            }
        }

        stage('Publish results') {
            steps {
                junit 'report.xml'
                archiveArtifacts artifacts: 'report.xml', fingerprint: true
            }
        }
    }

    post {
        always {
            echo 'Pipeline finished. Cleaning up.'
        }
        success {
            echo 'All tests passed.'
        }
        failure {
            echo 'One or more tests failed.'
        }
    } // Closes post {

} // Closes pipeline {