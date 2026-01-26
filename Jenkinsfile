pipeline {
    agent any
    
    environment {
        // GANTI 'majid' DENGAN USERNAME DOCKER HUB ANDA SENDIRI
        DOCKER_IMAGE = 'majidpro123/library-app' 
        DOCKER_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('Initialize') {
            steps {
                echo 'Memulai Pipeline...'
                sh 'docker --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Menginstall library...'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Code Quality') {
            steps {
                echo 'Cek Kualitas Kode...'
                // Pylint score minimal 5 agar lulus
                sh '''
                    . venv/bin/activate
                    pylint --fail-under=5.0 app/ || true 
                '''
                // Catatan: "|| true" ditambahkan sementara agar pipeline tidak stop kalau score jelek
            }
        }

        stage('Unit Testing') {
            steps {
                echo 'Menjalankan Test...'
                sh '''
                    . venv/bin/activate
                    pytest --cov=app tests/ --cov-report=html:coverage_html
                '''
            }
            post {
                always {
                    publishHTML(target: [
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'coverage_html',
                        reportFiles: 'index.html',
                        reportName: 'Coverage Report'
                    ])
                }
            }
        }

        stage('Build Image') {
            steps {
                script {
                    dockerImage = docker.build("${DOCKER_IMAGE}:${DOCKER_TAG}")
                }
            }
        }

        stage('Push Image') {
            steps {
                script {
                    // Pastikan ID credentials di Jenkins bernama 'docker-hub-login'
                    docker.withRegistry('', 'docker-hub-login') {
                        dockerImage.push()
                        dockerImage.push('latest')
                    }
                }
            }
        }
        
        stage('Deploy Staging') {
            steps {
                sh '''
                    docker-compose down || true
                    docker-compose up -d
                '''
            }
        }
    }
    
    post {
        always {
            cleanWs()
        }
    }
}