import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def fallback_analysis(incident):

    return f"""
==================================================

            AI INCIDENT REPORT

==================================================

Pod Name
---------
{incident['pod']}

Current Status
--------------
{incident['status']}

Severity
--------
🔴 Critical

Root Cause
----------
The Kubernetes pod is unable to start because the
container image cannot be pulled from the registry.

Possible Reasons
----------------
• Incorrect Docker image name
• Wrong image tag
• Image does not exist
• Private registry authentication failure
• Kubernetes deployment configuration issue

Cluster Metrics
---------------
CPU Usage    : {incident['cpu']}
Memory Usage : {incident['memory']}

Impact
------
• Application is unavailable.
• Requests to this service will fail.
• Deployment remains unhealthy.

Recommended Actions
-------------------
1. Verify the Docker image name and tag.
2. Check imagePullSecrets.
3. Verify registry connectivity.
4. Rebuild and push the image if missing.
5. Redeploy the application.
6. Monitor pod status after restart.

Estimated Recovery Time
-----------------------
2 - 5 Minutes

AI Status
---------
Fallback Analysis (Gemini Unavailable)

==================================================
"""


def analyze_incident(incident):

    prompt = f"""
You are a Senior DevOps Site Reliability Engineer.

Analyze the following Kubernetes incident and produce
a professional incident report.

Pod Name:
{incident['pod']}

Status:
{incident['status']}

CPU Usage:
{incident['cpu']}

Memory Usage:
{incident['memory']}

Logs:
{incident['logs']}

Return the report in the following format only.

==================================================

AI INCIDENT REPORT

==================================================

Pod Name

Current Status

Severity

Root Cause

Possible Reasons

Impact

CPU Usage

Memory Usage

Recommended Actions

Estimated Recovery Time

==================================================

Keep the report concise, professional, and practical.
Do not include markdown.
"""

    try:

        model = genai.GenerativeModel("gemini-2.5-flash")

        response = model.generate_content(prompt)

        return response.text

    except Exception:

        return fallback_analysis(incident)