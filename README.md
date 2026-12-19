# API Usage Analysis

A small Python project that explores 200,000 API requests made between 18 September and 16 December 2025. It uses pandas for the analysis and matplotlib for the charts.

## Questions and findings

**1. Which endpoints are used the most?**
`text-to-image` is the most used, with 47,713 requests (about 24%).

![Requests per endpoint](output/requests_per_endpoint.png)

**2. Which countries send the most requests?**
The United States leads with 77,399 requests, followed by India (31,871) and the United Kingdom (20,655).

![Top 10 countries](output/top_countries.png)

**3. How many requests are there each day?**
About 2,222 on average.

![Requests per day](output/requests_per_day.png)

**4. Which endpoints are the slowest?**
The video endpoints. `video-to-video` has the highest median response time, at about 22 seconds. Every endpoint that doesn't generate video has a median under 2.5 seconds.

![Median response time per endpoint](output/response_time.png)

**5. How many requests fail, and why?**
About 13% of requests fail. The most common error is 429 (too many requests), followed by 500 (server error).

![Failed requests by status code](output/errors.png)

## Run it

```bash
git clone https://github.com/devsahm/api-usage-analysis.git
cd api-usage-analysis
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

The script prints the results and saves the charts in `output/`.

## Project structure

- `main.py`: the analysis script
- `data/api_usage.csv`: the request data
- `output/`: the charts
