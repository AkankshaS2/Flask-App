pipeline {
    agent any

    environment {
        // Name your image
        IMAGE_NAME = "flask-app"
        CONTAINER_NAME = "flask-app-container"
    }

    stages {
        stage('Checkout') {
            steps {
                // This pulls your latest code if you are using Git
                checkout scm
            }
        }

        stage('Stop Existing Container') {
            steps {
                script {
                    // In Windows Batch, "|| exit 0" tells Jenkins to keep going even if the container isn't found
                    bat """
                    docker stop ${CONTAINER_NAME} || exit 0
                    docker rm ${CONTAINER_NAME} || exit 0
                    """
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                // Build the new image using the Dockerfile in the directory
                bat "docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest ."
            }
        }

        stage('Test') {
            steps {
                echo 'Running tests...'
                // Optional: Add python test commands here if you have them, e.g., bat "pytest"
            }
        }

        stage('Deploy/Run Container') {
            steps {
                // Run the newly built container
                bat "docker run -d -p 5000:5000 --name ${CONTAINER_NAME} ${IMAGE_NAME}:latest"
            }
        }
    }
}