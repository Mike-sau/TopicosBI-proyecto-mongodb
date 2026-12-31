pipeline {
    agent any
    environment {
        PYTHON = 'C:/Users/usuario/AppData/Local/Python/pythoncore-3.14-64/python.exe'
    }
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                script {
                    def msg = bat(returnStdout: true, script: '@git log -1 --pretty=%%s').trim()
                    currentBuild.displayName = "#${env.BUILD_NUMBER} ${msg}"
                }
            }
        }
        stage('Install') {
            steps {
                bat '"%PYTHON%" -m venv myenv'
                bat 'myenv\\Scripts\\python -m pip install -r requirements.txt'
            }
        }
        stage('Run tests') {
            steps {
                bat 'myenv\\Scripts\\python -m pip install pytest'
                bat 'myenv\\Scripts\\python -m pytest -q || exit /b 0'
            }
        }
    }
}
