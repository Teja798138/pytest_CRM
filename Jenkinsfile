pipeline {
    agent any 
    environment {
        STAGE_URL = "http://zencast.nixy.stg-drove.phonepe.nb6"
        USER_SERVICE_URL = "http://userservice.nixy.stg-drove.phonepe.nb6"
        AUTH_URL = "https://olympus-im-stage.phonepe.com/olympus/im/v1/auth/login"
        AUTH_USER = "voduri.quali.con@phonepe.com"
        AUTH_PASS = "Tejamech1@"
        AUTH_CLIENT_ID = "olympusim"
        TARGET_ENV = "stage"
    }
    stages {
        stage('Checkout') {
            steps {

                checkout scm
                
            }
        }

        stage('Setup Environment & Install Dependencies') {
            steps {
                // Combine venv creation and dependency install into one shell block
                sh '''#!/bin/bash
                echo "Setting up virtual environment and installing dependencies..."
                # NOTE: For stability, use the exact python executable if known (e.g., /usr/bin/python3)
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
                // Activate the virtual environment in the same shell before running pytest
                sh '''#!/bin/bash
                . venv/bin/activate
                # The PYTEST_MARK variable substitution is correct for Groovy shell
                pytest --alluredir=Reports/allure-results -m sanity_inbox_notification --junitxml=report.xml ${PYTEST_MARK:+-m $PYTEST_MARK}
                pytest --alluredir=Reports/allure-results -m sanity_pn_notification_with_cta --junitxml=report.xml ${PYTEST_MARK:+-m $PYTEST_MARK}
                pytest --alluredir=Reports/allure-results -m sanity_pn_text_notification --junitxml=report.xml ${PYTEST_MARK:+-m $PYTEST_MARK}
                '''
            }
        }

        stage('Generate Allure Report') {
            steps {
                sh '''#!/bin/bash
                export PATH="/opt/homebrew/bin:$PATH"
                . venv/bin/activate
                allure generate Reports/allure-results --clean -o Reports/allure-report
                '''
            }
        }

        stage('Publish results') {
            steps {
                junit 'report.xml'
                archiveArtifacts artifacts: 'report.xml', fingerprint: true
                archiveArtifacts artifacts: 'Reports/allure-report/**', fingerprint: true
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
    } 
}