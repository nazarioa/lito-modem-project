FROM python:3.11-slim
RUN pip install snmpsim
RUN groupadd --system snmpsim && useradd --system -g snmpsim snmpsim
COPY data /data
CMD ["snmpsim-command-responder", "--process-user", "snmpsim", "--process-group", "snmpsim", "--agent-udpv4-endpoint=0.0.0.0:1161", "--data-dir=/data"]
