FROM postgres:14.2-bullseye

ENV TZ Asia/Jakarta

ENV POSTGRES_USER: primeval
ENV POSTGRES_DB: primeval
ENV POSTGRES_PASSWORD: Primeval
ENV POSTGRES_HOST_AUTH_METHOD=trust

ARG NB_USER="primeval"
ARG NB_UID="2000"
ARG NB_GID="200"
ENV HOME="/home/${NB_USER}"

USER root
ENV DEBIAN_FRONTEND noninteractive

RUN apt-get update --yes && apt-get upgrade --yes && \
    apt-get install --yes --no-install-recommends \ 
        sudo && \
    apt-get clean && rm -rf /var/lib/apt/lists/* && \
    echo "en_US.UTF-8 UTF-8" > /etc/locale.gen 

# Copy a script that we will use to correct permissions after running certain commands
COPY .devcontainer/postgre/scripts/* /usr/local/bin/

RUN change_passwd && \
    fix-permissions "${HOME}" && \
    rm -rf /usr/local/bin/change_passwd

RUN postgres_init && \
    rm -rf /usr/local/bin/change_passwd /usr/local/bin/postgres_init

#USER root
