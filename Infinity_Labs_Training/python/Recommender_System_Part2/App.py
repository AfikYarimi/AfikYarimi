from flask import Flask, request, render_template
import Recommendations

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    movies = None
    if request.method == "POST":
        user_id = int(request.form.get("user_id"))
        if not (1 <= user_id <= 6000):
            raise ValueError("User ID must be between 1 and 6000")
        movies_df = Recommendations.get_recommendations(user_id=user_id, k=8)
        movies = movies_df.to_dict(orient="records")

    return render_template(
        "index.html",
        movies=movies,
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)