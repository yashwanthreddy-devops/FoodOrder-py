pipeline {
    agent any

    stages {
        stage('code') {
            steps {
                git branch: 'main', url: 'https://github.com/yashwanthreddy-devops/FoodOrder-py.git'
            }
        }
        stage('build') {
            steps {
                sh 'docker build -t foodimage:v1 .'
            }
        }
        stage('registry'){
            steps {
                script {
                    withDockerRegistry(credentialsId: 'dockerhubregistry') {
                    sh 'docker tag foodimage:v1 yashwanthreddydevops/foodorderapp:foodimgv1'
                    sh 'docker push yashwanthreddydevops/foodorderapp:foodimgv1'
                    }
                }
            }
        }
        stage('deploy'){
            steps {
                sh 'docker run -itd --name cont2 -p 1028:5000 yashwanthreddydevops/foodorderapp:foodimgv1'
            }
        }
    }
}
