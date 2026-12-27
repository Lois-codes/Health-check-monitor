from flask import Flask, jsonify
import requests
import time

services=[
    {
        "name": "Google",
        "url": "https://www.google.com"
    },
    {
        "name": "HTTPBin",
        "url": "https://httpbin.org/status/200"
    },
    {
        "name":"JSONPlaceholder",
        "url":"https://jsonplaceholder.typicode.com/posts/1"
    }
]
def check_service(service):
    start_time= time.perf_counter()
    try:
        response= requests.get(service["url"])
        response_time = round(
            (time.perf_counter() - start_time) * 1000,2
        )
        is_healthy = 200 <= response.status_code < 400
        return {
             "name": service["name"],
             "url": service["url"],
             "status": "Healthy" if is_healthy else "Unhealthy",
             "status_code": response.status_code,
             "response_time_ms": response_time,
             "error": None
    }
    except requests.exceptions.RequestException as error:
       response_time = round(
          (time.perf_counter() - start_time) * 1000, 2
       )
       return {
          "name": service["name"],
          "url": service["url"],
          "status": "Unhealthy",
          "status_code": None,
          "response_time_ms": response_time,
          "error": str(error)
       }

app = Flask(__name__)
@app.route("/health", methods=["GET"])
def health():
    results= [check_service(service) for service in services]
    healthy_count = sum(
        1 for result in results
        if result["status"] == "Healthy"
    )
    unhealthy_count= len(results) - healthy_count
    overall_status= (
        "Healthy" if unhealthy_count == 0 else "Degraded"
    )
    health_data= {
        "overall_status": overall_status,
        "total_services": len(services),
        "healthy_services": healthy_count,
        "unhealthy_services": unhealthy_count,
        "services": results
    }

    if unhealthy_count > 0:
        return jsonify(health_data), 503
    return jsonify(health_data), 200

if __name__=="__main__":
    app.run(debug=True)