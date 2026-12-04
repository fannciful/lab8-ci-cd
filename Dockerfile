FROM jenkins/jenkins:lts-jdk21

USER root

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 python3-pip python3-venv \
    chromium chromium-driver curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

ARG ALLURE_VERSION=2.32.0

RUN curl -fsSL https://repo.maven.apache.org/maven2/io/qameta/allure/allure-commandline/${ALLURE_VERSION}/allure-commandline-${ALLURE_VERSION}.tgz \
    | tar -xz -C /opt \
    && ln -s /opt/allure-${ALLURE_VERSION}/bin/allure /usr/local/bin/allure

USER jenkins

RUN jenkins-plugin-cli --plugins workflow-aggregator git pipeline-stage-view htmlpublisher
