pipeline {
    agent any

    stages {
        stage ('Test') {
            steps {
                sh '''
                    python3 -m venv pybuilder_env
                    source pybuilder_env/bin/activate
                    pip install pybuilder
                    export PYTHONPATH=$PYTHONPATH:$(pwd)
                    pyb
                '''
            }
        }
    }
}