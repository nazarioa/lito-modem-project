FROM python:3.11-slim
RUN pip install snmpsim
COPY data /data
EXPOSE 161/udp
CMD ["snmpsim-command-responder", "--agent-udpv4-endpoint=0.0.0.0:161", "--data-dir=/data"]
