pipeline {
  agent any
  environment { APP = '/home/kali/sujet9/app' }
  stages {
    stage('Secrets (Gitleaks)') {
      steps {
        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
          sh 'docker run --rm -v $APP:/repo zricethezav/gitleaks:latest detect --source /repo -v'
        }
      }
    }
    stage('SAST (Semgrep)') {
      steps {
        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
          sh 'docker run --rm -v $APP:/src returntocorp/semgrep:latest semgrep --config p/python --config p/security-audit --error /src'
        }
      }
    }
    stage('Build image') {
      steps { sh 'docker build -t sujet9-app:ci $APP' }
    }
    stage('Image & deps (Trivy)') {
      steps {
        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
          sh 'docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v trivy-cache:/root/.cache/ aquasec/trivy:latest image --scanners vuln --severity HIGH,CRITICAL --exit-code 1 sujet9-app:ci'
        }
      }
    }
  }
}
