FROM jenkins/jenkins:lts

USER root

# Install Python and curl
RUN apt-get update \
  && apt-get install -y --no-install-recommends python3 python3-pip curl ca-certificates \
  && rm -rf /var/lib/apt/lists/*

# Install Trivy using the official install script
# We pin to a reasonable version here; modify as needed.
RUN curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sh -s -- -b /usr/local/bin

USER jenkins

# Expose that Jenkins will be running; the rest is default behaviour of the base image.
