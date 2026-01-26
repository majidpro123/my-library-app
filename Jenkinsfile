pipeline {
    agent any
    
    environment {
        // Sesuaikan dengan Username Docker Hub Anda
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
                    
                    # [SECURITY FIX] Update pip ke versi terbaru agar lolos scan
                    pip install --upgrade pip
                    
                    pip install -r requirements.txt
                    
                    # [SECURITY] Install Scanner Keamanan
                    pip install safety
                '''
            }
        }

        stage('Code Quality & Security') {
            steps {
                echo 'Cek Kualitas Kode & Keamanan (Gate 1)...'
                sh '''
                    . venv/bin/activate
                    
                    # 1. STATIC CODE ANALYSIS (Linting)
                    echo "Jalankan Pylint..."
                    pylint --fail-under=5.0 app/
                    
                    # 2. SECURITY SCANNING
                    echo "Jalankan Security Scan..."
                    # MENAMBAHKAN EXCEPTION (IGNORE):
                    # -i 77680 : Ignore Requests CVE (Patch belum tersedia luas)
                    # -i 72809 : Ignore Gunicorn CVE (Belum ada versi 23.x)
                    safety check -i 77680 -i 72809
                '''
            }
        }

        stage('Unit Testing') {
            steps {
                echo 'Menjalankan Test (Gate 2)...'
                sh '''
                    . venv/bin/activate
                    pylint --fail-under=5.0 app/
                    pytest --cov=app tests/ --cov-report=html:coverage_html
                '''
                
                // --- INI PERUBAHANNYA ---
                // Kita simpan arsip DI SINI (saat file masih ada), bukan di akhir.
                archiveArtifacts artifacts: 'requirements.txt, app/**/*.py', fingerprint: true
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
                    docker.withRegistry('', 'docker-hub-login') {
                        dockerImage.push()
                        dockerImage.push('latest')
                    }
                }
            }
        }
        
        stage('Deploy Staging') {
            steps {
                echo 'Deploying to Staging...'
                sh '''
                    # 1. Hapus container lama (Opsional tapi bersih)
                    docker rm -f perpustakaan-app perpustakaan-db || true
                    
                    # 2. Matikan service
                    docker-compose down --volumes --remove-orphans || true
                    
                    # 3. WAJIB: Download image terbaru dari Docker Hub
                    docker-compose pull

                    # 4. Nyalakan ulang (Build ulang prometheus & force recreate app)
                    docker-compose up -d --build --force-recreate
                '''
                
                // HEALTH CHECK
                echo 'Verifying Staging Deployment...'
                sleep 15 
                sh 'curl -f http://host.docker.internal:8000/api/books || exit 1'
            }
        }

        // PRODUCTION SEMI-AUTO (Menutup Kekurangan 1)
        stage('Approval Production') {
            steps {
                input message: 'Staging Sukses. Lanjut deploy ke Production?', ok: 'Deploy Now!'
            }
        }

        stage('Deploy Production') {
            steps {
                echo 'Deploying to Production Server (Simulasi)...'
                // Karena di laptop cuma ada satu, kita anggap sukses jika staging aman
                echo 'Production Deployment Success!'
            }
        }
    }
    
    post {
        // 1. Selalu bersihkan workspace (Housekeeping)
        always {
            cleanWs()
        }

        // 2. Simulasi Notifikasi SUKSES
        success {
            script {
                echo "---------------------------------------------------------"
                echo "✅ PIPELINE SUCCESS - NOTIFICATION SIMULATION"
                echo "To: majidramadhani@gmail.com"
                echo "Subject: SUCCESS: Library App Build #${env.BUILD_NUMBER}"
                echo "Body: Deployment berhasil! Docker Image: ${DOCKER_IMAGE}:${DOCKER_TAG}"
                echo "---------------------------------------------------------"
            }
        }

        // 3. Simulasi Notifikasi GAGAL
        failure {
            script {
                echo "---------------------------------------------------------"
                echo "❌ PIPELINE FAILED - NOTIFICATION SIMULATION"
                echo "To: majidramadhani@gmail.com"
                echo "Subject: FAILED: Library App Build #${env.BUILD_NUMBER}"
                echo "Body: Silakan cek logs Jenkins untuk debugging."
                echo "---------------------------------------------------------"
            }
        }
    }
}