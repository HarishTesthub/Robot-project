# ELK (Elasticsearch / Logstash / Kibana) - local compose

Run a single-node ELK stack locally for development/testing.

Quick start:

```bash
docker compose -f elk/docker-compose.yml up -d
```

Services:
- Elasticsearch: http://localhost:9200
- Kibana: http://localhost:5601
- Logstash: listens on TCP 5044 (expects JSON lines)

Logstash pipeline is in `elk/logstash/pipeline/logstash.conf`.

Notes:
- This is a minimal, single-node setup for local use only. Do not use in production.
- Elasticsearch security is disabled here for simplicity. Adjust as needed.
