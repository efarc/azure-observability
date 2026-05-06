from flask import Flask, request, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# ✅ Add status label
http_requests_total = Counter(
    'http_requests_total',
    'Total HTTP Requests',
    ['method', 'endpoint', 'status']
)

@app.before_request
def before_request():
    request.start_time = None

@app.after_request
def after_request(response):
    http_requests_total.labels(
        method=request.method,
        endpoint=request.path,
        status=str(response.status_code)
    ).inc()
    return response

# ✅ Normal endpoint
@app.route('/')
def home():
    return "Hello from AKS Observability!"

# ✅ Error simulation endpoint (VERY IMPORTANT)
@app.route('/error')
def error():
    return "Something went wrong!", 500

# ✅ Metrics endpoint
@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)