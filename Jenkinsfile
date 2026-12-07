pipeline {
    agent any

    environment {
        FA_EMAIL    = credentials('FA_EMAIL')
        FA_PASSWORD = credentials('FA_PASSWORD')
    }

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
