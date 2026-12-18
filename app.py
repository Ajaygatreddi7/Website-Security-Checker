
from flask import Flask, render_template, request, send_file
from scanner import scan_website
from report import generate_pdf
from database import (
    initialize_database,
    save_scan,
    get_scan_history,
    get_dashboard_stats
)

app = Flask(__name__)

# Initialize database
initialize_database()


# Calculate security score
def calculate_risk(results):

    warnings = sum(
        1 for item in results
        if item["status"] == "WARNING"
    )

    failures = sum(
        1 for item in results
        if item["status"] == "FAIL"
    )

    score = max(0, 100 - warnings * 10 - failures * 20)

    if score >= 80:
        level = "Low Risk"
    elif score >= 50:
        level = "Medium Risk"
    else:
        level = "High Risk"

    return score, level


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    results = None
    website = ""
    risk_score = None
    risk_level = ""

    if request.method == "POST":

        website = request.form.get("website", "").strip()

        if website:

            results = scan_website(website)

            if isinstance(results, list):

                risk_score, risk_level = calculate_risk(results)

                # Save scan in database
                save_scan(
                    website,
                    risk_score,
                    risk_level,
                    results
                )

    history = get_scan_history()
    stats = get_dashboard_stats()

    return render_template(
        "index.html",
        results=results,
        website=website,
        risk_score=risk_score,
        risk_level=risk_level,
        history=history,
        stats=stats
    )


# PDF download
@app.route("/download_report", methods=["POST"])
def download_report():

    website = request.form.get("website", "").strip()

    if not website:
        return "Website URL is required.", 400

    results = scan_website(website)

    if not isinstance(results, list):
        return "Unable to generate PDF report.", 400

    risk_score, risk_level = calculate_risk(results)

    pdf_file = generate_pdf(
        website,
        results,
        risk_score,
        risk_level
    )

    return send_file(
        pdf_file,
        as_attachment=True,
        download_name="website_security_report.pdf",
        mimetype="application/pdf"
    )


if __name__ == "__main__":
    app.run(debug=True)
