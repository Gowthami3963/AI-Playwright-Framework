pipeline {
  agent any
  environment { HEADLESS = '1'; PLAYWRIGHT_CHANNEL = 'chromium' }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Python and browser setup') {
      steps {
        sh 'python3 -m venv .venv'
        sh '.venv/bin/pip install -r requirements.txt'
        sh '.venv/bin/python -m playwright install --with-deps chromium'
      }
    }
    stage('Run tests') { steps { sh '.venv/bin/python -m pytest' } }
  }
  post { always { allure includeProperties: false, results: [[path: 'allure-results']] } }
}
