# ELK stack for monitoring

This directory contains a local ELK stack example for log monitoring.

## Components

- Elasticsearch: http://localhost:9200
- Kibana: http://localhost:5601
- Logstash: listens on TCP 5044 for JSON log input

## Start the stack

```bash
docker compose -f elk/docker-compose.yml up -d
```

## New monitoring pipelines

### Pipeline 1
- `elk/logstash/pipeline/logstash.conf`
- accepts JSON lines over TCP on port 5044
- sends logs to Elasticsearch using the index pattern `%{[@metadata][beat]}-%{+YYYY.MM.dd}`

### Pipeline 2: `elk/logstash/pipeline/monitoring.conf`
- accepts plain text lines over TCP on port 5045
- parses logs with a simple grok expression
- sends monitoring events to Elasticsearch index `monitoring-%{+YYYY.MM.dd}`

## Run instructions

1. Start ELK:

   ```bash
   docker compose -f elk/docker-compose.yml up -d
   ```

2. Send data to pipeline 1:

   ```bash
   printf '{"message":"hello","type":"app"}\n' | nc localhost 5044
   ```

3. Send data to pipeline 2:

   ```bash
   printf 'status=ok service=web latency=123' | nc localhost 5045
   ```

4. Open Kibana at http://localhost:5601
