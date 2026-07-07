Analyze the Apache access log located in the working directory (access.log).

Create a file named report.json in /app containing a valid JSON object with the following fields:

1. total_requests: the total number of log entries.
2. unique_ips: the number of unique client IP addresses.
3. top_path: the request path that appears most frequently in the log.

The output must be valid JSON and the values for all three fields must exactly match the contents of access.log.