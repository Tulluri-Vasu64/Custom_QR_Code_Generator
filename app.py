import os
import uuid
from flask import Flask, render_template, request, send_from_directory, flash, redirect, url_for
from utils.qr_generator import create_qr_code

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "change-this-secret-key")

OUTPUT_DIR = os.path.join(app.root_path, "static", "generated_qr")
os.makedirs(OUTPUT_DIR, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    qr_image = None
    if request.method == "POST":
        data = request.form.get("data", "").strip()
        fill_color = request.form.get("fill_color", "#123fbd")
        back_color = request.form.get("back_color", "#ffffff")
        size = request.form.get("size", "300")
        error_level = request.form.get("error_level", "M")
        border = 4 if request.form.get("border") == "on" else 1

        if not data:
            flash("Please enter text or a URL.", "error")
            return redirect(url_for("index"))

        try:
            size = max(150, min(int(size), 600))
            filename = f"qr_{uuid.uuid4().hex}.png"
            create_qr_code(
                data=data,
                output_path=os.path.join(OUTPUT_DIR, filename),
                fill_color=fill_color,
                back_color=back_color,
                box_size=max(5, size // 30),
                error_level=error_level,
                border=border
            )
            qr_image = filename
            flash("Your QR code was generated successfully!", "success")
        except ValueError as exc:
            flash(str(exc), "error")
        except Exception:
            flash("Unable to generate the QR code. Please check your input and settings.", "error")

    return render_template("index.html", qr_image=qr_image)

@app.route("/download/<filename>")
def download(filename):
    if not filename.startswith("qr_") or not filename.endswith(".png") or "/" in filename or "\\" in filename:
        flash("Invalid file request.", "error")
        return redirect(url_for("index"))
    return send_from_directory(OUTPUT_DIR, filename, as_attachment=True)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
