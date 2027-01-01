pipeline{
    agent any
    stages{
        stage('Build'){
            steps{
                echo 'Building application'
                sh 'python3 -m py_compile app.py'
            }
        }
        stage('Test'){
            steps{
                echo 'Testing Application'
                sh 'python3 -m py_compile test_app.py'
            }
        }
        stage('Deploy'){
            steps{
                echo 'Deploying the application'
                sh 'python3 app.py'
            }
        }
    }
}