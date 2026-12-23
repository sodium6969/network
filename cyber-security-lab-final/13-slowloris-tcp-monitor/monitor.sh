#!/bin/bash
# Logs open connections + server response to results.csv every 2 seconds.
echo "Time,Established_Connections,HTTP_Status,Response_Time" > results.csv
for i in $(seq 1 15); do
  T=$(date +%H:%M:%S)
  C=$(ss -tn state established '( dport = :80 or sport = :80 )' | grep -c ":80")
  R=$(curl -o /dev/null -s -w "%{http_code},%{time_total}" http://127.0.0.1/ --max-time 5)
  echo "$T,$C,$R" | tee -a results.csv
  sleep 2
done
