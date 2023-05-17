FROM python:3.9.10-slim-bullseye

ENV PYTHONUNBUFFERED 1

ARG NB_USER="primeval"
ARG NB_UID="2000"
ARG NB_GID="200"
ENV HOME="/home/${NB_USER}"

USER root
ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update --yes && apt-get upgrade --yes && \
    apt-get install --yes --no-install-recommends \ 
        sudo && \
    #    wget build-essential libreadline-dev libncursesw5-dev \
    #    tk-dev libgdbm-dev libc6-dev libbz2-dev libffi-dev libssl-dev libsqlite3-dev \
    #    zlib1g-dev libncurses5-dev libnss3-dev && \
    apt-get clean && rm -rf /var/lib/apt/lists/* && \
    echo "en_US.UTF-8 UTF-8" > /etc/locale.gen 

# Copy a script that we will use to correct permissions after running certain commands
COPY .devcontainer/django/scripts/* /usr/local/bin/

RUN change_passwd && \
    fix-permissions "${HOME}" && \
    rm -rf /usr/local/bin/change_passwd

RUN mkdir /workspace
WORKDIR /workspace
ADD .devcontainer/django/requirements.txt /workspace/
RUN fix-permissions /workspace/
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
ADD . /workspace/
