FROM zricethezav/gitleaks:v8.21.2 AS gitleaks
FROM python:3.12-slim
COPY --from=gitleaks /usr/bin/gitleaks /usr/local/bin/gitleaks
RUN pip install --no-cache-dir bandit==1.7.10 semgrep==1.86.0 pip-audit==2.7.3 cyclonedx-bom==4.6.1 "setuptools<81"
ENV SEMGREP_ENABLE_VERSION_CHECK=0
WORKDIR /work
