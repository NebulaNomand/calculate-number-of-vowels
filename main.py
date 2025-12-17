from flask import Flask, render_template, request

app = Flask(__name__)

def count_vowels(text):
    """Calculates the total number of vowels in a given string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

@app.route("/", methods=["GET", "POST"])
def index():
    count = None
    original_text = ""
    if request.method == "POST":
        original_text = request.form.get("user_input", "")
        count = count_vowels(original_text)
    
    return render_template("index.html", count=count, text=original_text)

if __name__ == "__main__":
    app.run(debug=True)
