from flask import Flask, render_template, request

app = Flask(__name__)

# Global state for tracking
previous_score = 0
current_score = 0
attempt = 1
last_score = 0
prev_nm, prev_sd, prev_os = 0, 0, 0
nm, sd, os = 0, 0, 0

students_marks = [12, 10, 8, 9, 11, 7, 13, 6, 10, 9]

# --- Question Sets ---
set1 = [
    {"id":"q1","question":"The Newton-Raphson method is used to:","options":["Solve linear equations","Find roots of equations","Integrate functions","Solve matrices"],"answer":"Find roots of equations"},
    {"id":"q2","question":"Bisection method requires:","options":["Derivative","Initial guess","Interval where sign changes","Matrix"],"answer":"Interval where sign changes"},
    {"id":"q3","question":"Single Responsibility Principle means:","options":["One class = one job","One method = many jobs","Multiple classes = one job","No responsibility"],"answer":"One class = one job"},
    {"id":"q4","question":"Open/Closed Principle states:","options":["Classes should be closed always","Open for extension, closed for modification","Open for modification","None"],"answer":"Open for extension, closed for modification"},
    {"id":"q5","question":"Process scheduling is done by:","options":["Compiler","OS","CPU","RAM"],"answer":"OS"},
    {"id":"q6","question":"Deadlock requires:","options":["One condition","Two conditions","Four conditions","No condition"],"answer":"Four conditions"}
]

@app.route('/')
def home(): return render_template("welcome.html")

@app.route('/login')
def login(): return render_template("login.html")

@app.route('/terms', methods=["POST"])
def check_login():
    if request.form.get("username") == "little9468" and request.form.get("password") == "Hello@123":
        return render_template("terms.html")
    return "Invalid Login ❌"

@app.route('/exam')
def exam():
    return render_template("index.html", questions=set1) # Simplifying for demo

@app.route('/submit', methods=["POST"])
def submit():
    global attempt, last_score, previous_score, current_score, nm, sd, os, prev_nm, prev_sd, prev_os
    
    # Save old data for "Consistency" check
    prev_nm, prev_sd, prev_os = nm, sd, os
    nm, sd, os = 0, 0, 0
    score = 0
    total_q = 6
    correct_q = 0

    for q in set1:
        user_ans = request.form.get(q["id"])
        if user_ans == q["answer"]:
            score += 2
            correct_q += 1
            q_num = int(q["id"][1:])
            if q_num <= 2: nm += 2
            elif q_num <= 4: sd += 2
            else: os += 2

    previous_score = last_score
    current_score = score
    last_score = score
    attempt += 1
    
    accuracy = (correct_q / total_q) * 100
    students = students_marks + [score]
    rank = sorted(students, reverse=True).index(score) + 1

    return render_template("result.html", score=score, total=total_q*2, rank=rank, 
                           total_students=len(students), accuracy=accuracy)

@app.route('/analysis')
def analysis():
    improvement = current_score - previous_score
    return render_template("analysis.html", prev=previous_score, curr=current_score, 
                           improvement=improvement, nm=nm, sd=sd, os=os, 
                           prev_nm=prev_nm, prev_sd=prev_sd, prev_os=prev_os)

if __name__ == '__main__':
    app.run(debug=True)