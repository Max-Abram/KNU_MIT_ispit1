pipeline {
    agent any

    triggers {
        pollSCM('* * * * *')
    }

    environment {
        IMAGE        = 'maxabram/progression-bilet23'
        CONTAINER    = 'progression-bilet23'
        DOCKER_CREDS = credentials('Docker')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            agent {
                docker {
                    image 'python:3.11-alpine'
                    args '-u root'
                }
            }
            steps {
                sh 'pip install --no-cache-dir -r requirements.txt'
                sh 'python3 -m unittest discover -v'
            }
        }

        stage('Build & Push') {
            steps {
                sh 'docker build -t $IMAGE:latest .'
                sh 'echo "$DOCKER_CREDS_PSW" | docker login -u "$DOCKER_CREDS_USR" --password-stdin'
                sh 'docker push $IMAGE:latest'
                sh 'docker logout'
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker rm -f $CONTAINER || true'
                sh 'docker run -d -p 5000:5000 --name $CONTAINER $IMAGE:latest'
            }
        }
    }
}