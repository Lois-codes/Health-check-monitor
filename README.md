#Service Health Checker
Built with Python and Flask. Monitors three external services and provides health information through a /health endpoint.

#Requirements
1.Python
2.Flask
3.Requests

#What It Does
1.Monitors three external endpoints.
2.Checks HTTP response status codes.
3.Measures response times in milliseconds.
4.Handles connection errors and timeouts.
5.Reports the overall health of monitored services.
6.Exposes health metrics through a JSON endpoint.

#How To Run
1.Install Ptyhon.
2.Install dependencies 
   python -m pip install -r requirements.txt
3.Start the application.
    python app.py
4.Visit:
     http://127.0.0.1:5000/health

#Monitoring Behaviour
1.Checks all three endpoints whenever the /health endpoint is requested.