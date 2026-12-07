pipeline {
    agent any

    stages {
        stage('Run Playwright Script') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                    playwright install chromium
                    python app.py
                '''
            }
        }
    }
}
