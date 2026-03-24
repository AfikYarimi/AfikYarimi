from flask import Flask, request, render_template
import Get_Movies_Prediction as mp
import pandas as pd
from Train_users_kNN_Model import users_weights


app = Flask(__name__)

min_age = 7
max_age = 70
age_options = [i for i in range(min_age, max_age + 1)]
gender_options = ("M", "F")
occupation_options = ('technician', 'other', 'writer', 'executive', 'administrator', 'student', 'lawyer', 'educator',
                      'scientist', 'entertainment', 'programmer', 'librarian', 'homemaker', 'artist', 'engineer',
                      'marketing', 'none', 'healthcare', 'retired', 'salesman', 'doctor')

@app.route("/", methods=["GET", "POST"])
def index():
    movies = None
    if request.method == "POST":
        age = request.form.get("age")
        gender = request.form.get("gender")
        occupation = request.form.get("occupation")
        new_user = pd.DataFrame({'Age': [age], 'Gender': [gender], 'Occupation': [occupation]})
        movies_df = mp.recommended_movies(new_user, movies_num=8)
        movies = movies_df.to_dict(orient="records")

    return render_template(
        "index.html",
        age_options=age_options,
        gender_options=gender_options,
        occupation_options=occupation_options,
        movies=movies
    )

if __name__ == "__main__":
    app.run(debug=True)