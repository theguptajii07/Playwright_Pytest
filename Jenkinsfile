pipeline {
    agent {
        docker {
            image 'https://microsoft.com'
            args '--ipc=host'
        }
    }

    stages {
        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Run Playwright Script') {
            steps {
                // Replace main.py with app.py if this script is inside app.py
                sh 'python app.py'
            }
        }
    }
}
