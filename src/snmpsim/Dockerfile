FROM python:3.11-slim
RUN pip install snmpsim
RUN groupadd --system snmpsim && useradd --system -g snmpsim snmpsim
COPY data /data
EXPOSE 161/udp
CMD ["snmpsim-command-responder", "--process-user", "snmpsim", "--process-group", "snmpsim", "--agent-udpv4-endpoint=0.0.0.0:161", "--data-dir=/data"]
