from fastapi import FastAPI
from app.api import endpoints
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

# Initialize FastAPI with title
app = FastAPI(title="Agentic Reports (v0.01)")

# Mount static files directory if it exists
static_dir = Path("app/static")
if static_dir.exists():
    app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", include_in_schema=False)
async def root():
    """Landing page with links to documentation and example report generation."""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Agentic Reports API</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
                line-height: 1.6;
            }
            h1 {
                color: #333;
                border-bottom: 1px solid #eee;
                padding-bottom: 10px;
            }
            .card {
                border: 1px solid #ddd;
                border-radius: 8px;
                padding: 20px;
                margin-bottom: 20px;
                background-color: #f9f9f9;
            }
            .button {
                display: inline-block;
                background-color: #4CAF50;
                color: white;
                padding: 10px 20px;
                text-decoration: none;
                border-radius: 4px;
                margin-right: 10px;
                margin-top: 10px;
            }
            pre {
                background-color: #f5f5f5;
                padding: 10px;
                border-radius: 4px;
                overflow-x: auto;
            }
        </style>
    </head>
    <body>
        <h1>Welcome to Agentic Reports API</h1>

        <div class="card">
            <h2>Documentation & API Explorer</h2>
            <p>View the interactive API documentation and test the endpoints:</p>
            <a href="/docs" class="button">OpenAPI Docs (Swagger)</a>
            <a href="/redoc" class="button">ReDoc</a>
        </div>

        <div class="card">
            <h2>Quick Start</h2>
            <p>Generate a report on any topic using a POST request to the generate-report endpoint:</p>
            <pre>
curl -X 'POST' \\
  'http://localhost:8000/generate-report' \\
  -H 'accept: application/json' \\
  -H 'Content-Type: application/json' \\
  -d '{"topic": "AI in healthcare", "company_domain": "example.com"}'
            </pre>

            <h3>Enter topic and company/domain for report generation:</h3>
            <form id="reportForm" style="margin-top: 20px;">
                <div style="margin-bottom: 15px;">
                    <label for="topic">Topic:</label>
                    <input type="text" id="topic" name="topic" style="width: 100%; padding: 8px; margin-top: 5px;" placeholder="Enter research topic">
                </div>
                <div style="margin-bottom: 15px;">
                    <label for="company_domain">Company/Domain Name:</label>
                    <input type="text" id="company_domain" name="company_domain" style="width: 100%; padding: 8px; margin-top: 5px;" placeholder="Optional: Enter company or domain name">
                </div>
                <button type="submit" class="button">Generate Report</button>
            </form>

            <div id="result" style="margin-top: 20px; display: none;">
                <h3>Generated Report:</h3>
                <div id="reportContent" style="background-color: #f9f9f9; padding: 15px; border-radius: 5px; white-space: pre-wrap;"></div>
            </div>

            <script>
                document.getElementById('reportForm').addEventListener('submit', async function(e) {
                    e.preventDefault();

                    const topic = document.getElementById('topic').value;
                    const company_domain = document.getElementById('company_domain').value;

                    if (!topic) {
                        alert('Please enter a topic');
                        return;
                    }

                    document.getElementById('reportContent').innerText = 'Generating report... This may take a minute.';
                    document.getElementById('result').style.display = 'block';

                    try {
                        const response = await fetch('/generate-report', {
                            method: 'POST',
                            headers: {
                                'Content-Type': 'application/json',
                                'Accept': 'application/json'
                            },
                            body: JSON.stringify({
                                topic: topic,
                                company_domain: company_domain || null
                            })
                        });

                        const data = await response.json();
                        document.getElementById('reportContent').innerText = data.report;
                    } catch (error) {
                        document.getElementById('reportContent').innerText = 'Error generating report: ' + error.message;
                    }
                });
            </script>
        </div>

        <div class="card">
            <h2>Advanced Features</h2>
            <p>For more advanced report generation with custom parameters:</p>
            <a href="/docs#/default/generate_advanced_report_api_v1_generate_report_advanced_post" class="button">Advanced Report Settings</a>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

# Simple test endpoints
@app.get("/test", include_in_schema=False)
async def test():
    """Simple test endpoint to check if the API is running."""
    return {"status": "OK", "message": "Agentic Reports API is running"}

@app.get("/test-page", include_in_schema=False)
async def test_page():
    """Simple HTML test page to check if the API is running."""
    if static_dir.exists() and (static_dir / "test.html").exists():
        return FileResponse("app/static/test.html")
    else:
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Agentic Reports Test Page</title>
        </head>
        <body>
            <h1>Agentic Reports Server is Running!</h1>
            <p>If you can see this page, the server is running correctly.</p>
        </body>
        </html>
        """
        return HTMLResponse(content=html_content)

# Include API routes
app.include_router(endpoints.router)
