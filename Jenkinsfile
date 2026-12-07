pipeline {
    agent any

    environment {
        IMAGE_NAME     = 'student-grade-manager'
        CONTAINER_NAME = 'grade-manager'
        HOST_PORT      = '5000'
        CONTAINER_PORT = '5000'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME}:test .
                    docker run --rm ${IMAGE_NAME}:test sh -c '
                        pip install --no-cache-dir pytest &&
                        python -m py_compile app.py grades.py test_grades.py &&
                        python -m pytest -v -p no:cacheprovider &&
                        python -c "from app import app; assert app.test_client().get(chr(47)).status_code == 200"
                    '
                '''
            }
        }

        stage('Build') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .
                    docker image rm ${IMAGE_NAME}:test || true
                '''
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker stop ${CONTAINER_NAME} || true
                    docker rm ${CONTAINER_NAME} || true
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        --restart unless-stopped \
                        -p 127.0.0.1:${HOST_PORT}:${CONTAINER_PORT} \
                        ${IMAGE_NAME}:${BUILD_NUMBER}
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    sleep 3
                    docker ps --filter "name=${CONTAINER_NAME}" --filter "status=running" | grep ${CONTAINER_NAME}
                    docker exec ${CONTAINER_NAME} python -c "import urllib.request; assert urllib.request.urlopen('http://127.0.0.1:${CONTAINER_PORT}/').status == 200"
                '''
            }
        }
    }

    post {
        success {
            echo "Deployment succeeded! App is live at http://127.0.0.1:${HOST_PORT}"
        }
        failure {
            echo "Pipeline failed. Check console output."
            sh '''
                docker ps -a --filter name=${CONTAINER_NAME} || true
                docker logs --tail 50 ${CONTAINER_NAME} || true
            '''
        }
    }
}
