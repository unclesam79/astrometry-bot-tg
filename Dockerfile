# 1. Start with a clean Ubuntu Linux system
FROM ubuntu:20.04

# 2. Prevent Linux from asking us questions (like "What is your timezone?")
ENV DEBIAN_FRONTEND=noninteractive

# 3. Install the tools needed to BUILD Astrometry.net
# We group these to keep the image smaller
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    git \
    build-essential \
    pkg-config \
    swig \
    libcairo2-dev \
    libnetpbm10-dev \
    netpbm \
    libpng-dev \
    libjpeg-dev \
    zlib1g-dev \
    libbz2-dev \
    libcfitsio-dev \
    wcslib-dev \
    python3 \
    python3-pip \
    python3-dev \
    python3-numpy \
    python3-scipy \
    python3-pil \
    && rm -rf /var/lib/apt/lists/*

RUN ln -s /usr/include /usr/local/include/netpbm

# 4. Download and Install Astrometry.net
WORKDIR /tmp
RUN wget http://astrometry.net/downloads/astrometry.net-latest.tar.gz && \
    tar xvzf astrometry.net-latest.tar.gz && \
    cd astrometry.net-* && \
    make && \
    make py && \
    make extra && \
    make install

# 5. Clean up the build folder to save space
RUN rm -rf /tmp/astrometry.net-*

# 6. Add Astrometry binaries to the system PATH
ENV PATH="/usr/local/astrometry/bin:${PATH}"

# 7. Setup your Bot Project
WORKDIR /app
COPY requirements.txt .
RUN pip3 install -r requirements.txt

# 8. Copy your bot code into the container
COPY bot.py .
COPY astrometry.py .
COPY .env .

# 9. The command that runs when the container starts
CMD ["python3", "bot.py"]