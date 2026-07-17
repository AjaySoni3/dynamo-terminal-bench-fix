There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON
summary report to `/app/report.json` with the following fields:

1. `total_requests` — integer, the total number of request lines in the log.
2. `unique_ips` — integer, the number of distinct client IP addresses.
3. `top_path` — string, the URL path that appears most frequently.

Success criteria:
1. The file `/app/report.json` exists and contains valid JSON.
2. `total_requests` equals the number of non-empty lines in the log.
3. `unique_ips` equals the number of distinct IP addresses.
4. `top_path` equals the most frequent request path in the log.
