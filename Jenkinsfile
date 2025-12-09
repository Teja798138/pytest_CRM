pipeline {
    agent any 

    stages {
        // CORRECTION: The checkout steps must be inside a stage block.
        stage('Checkout') {
            steps {
                checkout([
                    $class: 'GitSCM',
                    branches: [[name: 'main']],
                    userRemoteConfigs: [[
                        url: 'git@gitlab.phonepe.com:voduri.quali.con/pytest_crm.git',
                        credentialsId: 'My_Phonepe_git' 
                    ]],
                    extensions: []
                ])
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
    } 
}