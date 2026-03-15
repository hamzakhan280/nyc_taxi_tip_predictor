"""
Hamza Khan Portfolio - Flask Application
A professional portfolio & services website for Hamza Khan.
"""

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ──────────────────────────────────────────────────────────────────────────────
# Routes
# ──────────────────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    """Render the Home page."""
    return render_template("index.html", active="home")


@app.route("/about")
def about():
    """Render the About page."""
    return render_template("about.html", active="about")


@app.route("/services")
def services():
    """Render the Services page."""
    return render_template("services.html", active="services")


@app.route("/contact")
def contact():
    """Render the Contact page."""
    return render_template("contact.html", active="contact")


@app.route("/contact", methods=["POST"])
def contact_submit():
    """Handle the Contact form submission (server-side validation)."""
    name    = request.form.get("name", "").strip()
    email   = request.form.get("email", "").strip()
    subject = request.form.get("subject", "").strip()
    message = request.form.get("message", "").strip()

    errors = []

    # --- Server-side validation ---
    if not name:
        errors.append("Name is required.")
    elif len(name) < 2:
        errors.append("Name must be at least 2 characters.")

    if not email:
        errors.append("Email is required.")
    elif "@" not in email or "." not in email.split("@")[-1]:
        errors.append("Please enter a valid email address.")

    if not subject:
        errors.append("Subject is required.")
    elif len(subject) < 3:
        errors.append("Subject must be at least 3 characters.")

    if not message:
        errors.append("Message is required.")
    elif len(message) < 10:
        errors.append("Message must be at least 10 characters.")

    if errors:
        return jsonify({"success": False, "errors": errors}), 400

    # In a production app you would send an email here.
    return jsonify({"success": True,
                    "message": "Thank you! Your message has been received."})


# ──────────────────────────────────────────────────────────────────────────────
# Entry point
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import os
    # Enable debug mode only when FLASK_DEBUG env var is set to "1"
    debug = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug, host="0.0.0.0", port=5001)
