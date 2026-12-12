
from flask import Flask, render_template_string

application = Flask(__name__)

@application.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Fai Alharbi | Cloud Project</title>
        <style>
            * {
                box-sizing: border-box;
            }
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #0f172a, #312e81);
                color: white;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .container {
                width: 90%;
                max-width: 850px;
                padding: 50px 30px;
                text-align: center;
                background: rgba(255,255,255,0.06);
                border: 1px solid rgba(255,255,255,0.15);
                border-radius: 24px;
            }
            .label {
                color: #c4b5fd;
                letter-spacing: 4px;
                font-size: 13px;
            }
            h1 {
                font-size: 42px;
                margin-bottom: 15px;
            }
            p {
                color: #cbd5e1;
                line-height: 1.8;
            }
            .status {
                display: inline-block;
                background: #064e3b;
                color: #6ee7b7;
                padding: 10px 20px;
                border-radius: 30px;
                margin: 20px 0;
                text-decoration: none;
            }
            .services {
                display: flex;
                flex-wrap: wrap;
                justify-content: center;
                gap: 10px;
                margin: 25px 0;
            }
            .service {
                background: #ffffff12;
                padding: 12px 18px;
                border-radius: 8px;
                color: #ddd6fe;
            }
            footer {
                border-top: 1px solid #ffffff20;
                padding-top: 25px;
                margin-top: 30px;
                color: #94a3b8;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="label">CLOUD ENGINEERING PROJECT</div>

            <h1>AWS Elastic Beanstalk</h1>

            <p>Scalable Web Application Deployment</p>

            <a class="status" href="/health">
                Check Application Health
            </a>

            <p>
                A cloud-based web application built with Python Flask,
                designed to support automatic scaling, load balancing,
                and infrastructure monitoring.
            </p>

            <div class="services">
                <span class="service">Elastic Beanstalk</span>
                <span class="service">Amazon EC2</span>
                <span class="service">Load Balancer</span>
                <span class="service">Auto Scaling</span>
                <span class="service">CloudWatch</span>
                <span class="service">Python Flask</span>
            </div>

            <footer>
                Implemented by <strong>Fai Alharbi</strong>
                <br><br>
                Cloud & DevOps Engineering
            </footer>
        </div>
    </body>
    </html>
    """)

@application.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)
ر
