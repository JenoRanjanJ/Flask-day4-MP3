from flask import Flask, render_template, redirect, url_for, flash
from forms import FeedbackForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-key"

@app.route("/", methods=["GET", "POST"])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        flash("Thanks for your feedback!", "success")
        return redirect(url_for("feedback"))
    if form.is_submitted() and not form.validate():
        flash("Please fix the errors below and resubmit.", "error")
    return render_template("feedback.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
