pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build and Test') {
            steps {
                sh 'docker-compose build'
                sh 'docker-compose up --abort-on-container-exit'
            }
        }

        stage('Report Results') {
            steps {
                sh 'docker-compose logs snmp-tests'
            }
        }
    }

    post {
        always {
            sh 'docker-compose down'
        }
    }
}
