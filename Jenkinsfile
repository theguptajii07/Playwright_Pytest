pipeline {
    agent any

    stages {
        stage('Run Playwright Script') {
            steps {
                sh '''
                    docker run --rm --ipc=host \
                      -v "$WORKSPACE":/app -w /app \
                      microsoft.com \
                      bash -c "pip install -r requirements.txt && python main.py"
                '''
            }
        }
    }
}
