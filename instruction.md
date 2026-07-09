There is an Apache-style access log at `/app/access.log`.

Parse the log and write a JSON summary to `/app/report.json` with exactly these keys:

- `total_requests`: the total number of request lines in the log.
- `unique_ips`: the number of distinct client IP addresses that appear.
- `top_path`: the request path (e.g. `/index.html`) that appears most often across all requests. If there is a tie, any of the tied paths is acceptable.

Example (values will differ based on the actual log):
`{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}`