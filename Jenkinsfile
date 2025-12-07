pipeline {
    agent any
    }


    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://gitlab.phonepe.com/iOS/crm_api_automation_pytest'
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''#!/bin/bash
                python -V
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Setup Environment') {
            steps {
                sh 'python3 -m venv venv'
                sh '. venv/bin/activate'
                }
            }
        }

        stage('Run tests') {
            steps {
                sh '''
                pytest -m sanity_crm_pn --junitxml=report.xml ${PYTEST_MARK:+-m $PYTEST_MARK}
                '''
            }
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
            echo 'Pipeline finished. Collecting logs and cleanup if needed.'
        }
        success {
            echo 'All tests passed.'
        }
        failure {
            echo 'One or more tests failed.'
        }
    }
}
