from flask import Flask, request, redirect, session

app = Flask(__name__)
app.config['SECRET_KEY'] = "secret123"

PASSWORD = "arouna123"


# 🎨 STYLE COMPLET (chimie + animation)
STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500&display=swap');

body {
    margin: 0;
    font-family: Roboto;
    background: linear-gradient(-45deg, #e0f2fe, #f0fdf4, #ecfeff, #fefce8);
    background-size: 400% 400%;
    animation: gradientMove 12s ease infinite;
    overflow-x: hidden;
    color: #0f172a;
}

@keyframes gradientMove {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* molécules flottantes */
.molecule{
    position: fixed;
    font-size: 30px;
    opacity: 0.15;
    animation: float 8s infinite ease-in-out;
    pointer-events: none;
}

.m1{ top:10%; left:10%; animation-duration: 6s; }
.m2{ top:70%; left:80%; animation-duration: 7s; }
.m3{ top:40%; left:60%; animation-duration: 9s; }
.m4{ top:80%; left:20%; animation-duration: 10s; }

@keyframes float{
    0%{ transform: translateY(0px) rotate(0deg);}
    50%{ transform: translateY(-30px) rotate(20deg);}
    100%{ transform: translateY(0px) rotate(0deg);}
}

/* header */
.header{
    text-align:center;
    padding:25px;
}

.header h1{
    margin:0;
    color:#0ea5e9;
    font-size:28px;
}

.header p{
    margin:5px;
    color:#475569;
    font-size:14px;
}

/* container */
.container{
    width:90%;
    max-width:850px;
    margin:auto;
    padding:20px;
}

/* card */
.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0 10px 25px rgba(0,0,0,0.08);
    margin-top:20px;
    border-left:5px solid #22c55e;
}

/* grid inputs */
.grid{
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:12px;
}

/* input */
input{
    padding:12px;
    border-radius:10px;
    border:1px solid #cbd5e1;
    background:#f8fafc;
    outline:none;
}

input:focus{
    border:1px solid #22c55e;
}

/* button */
button{
    width:100%;
    padding:12px;
    margin-top:10px;
    border:none;
    border-radius:10px;
    background: linear-gradient(90deg, #22c55e, #0ea5e9);
    color:white;
    font-weight:bold;
    cursor:pointer;
}

button:hover{
    opacity:0.9;
}

/* result */
.result-grid{
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:12px;
}

.box{
    background:#f8fafc;
    padding:15px;
    border-radius:12px;
    border:1px solid #e2e8f0;
    text-align:center;
}

a{
    color:#0ea5e9;
    text-decoration:none;
}
</style>
"""


# 🔐 LOGIN
@app.route("/", methods=["GET", "POST"])
def login():

    molecules = """
    <div class="molecule m1">⚛️</div>
    <div class="molecule m2">🧪</div>
    <div class="molecule m3">⚗️</div>
    <div class="molecule m4">🧫</div>
    """

    if request.method == "POST":
        if request.form["password"] == PASSWORD:
            session["logged_in"] = True
            return redirect("/home")
        return STYLE + molecules + "<div class='container'><div class='card'>❌ Mot de passe incorrect</div></div>"

    return STYLE + molecules + """
    <div class="header">
        <h1>🧪 Projet Thermodynamique</h1>
        <p>1ère Année en Procédés et Ingénierie Chimique</p>
        <p>SANGARE AROUNA</p>
    </div>

    <div class="container">
        <div class="card">
            <h3>🔐 Connexion au laboratoire</h3>

            <form method="POST">
                <input type="password" name="password" placeholder="Entrer le mot de passe" required>
                <button type="submit">Accéder</button>
            </form>
        </div>
    </div>
    """


# 🧪 HOME
@app.route("/home", methods=["GET", "POST"])
def home():

    if not session.get("logged_in"):
        return redirect("/")

    molecules = """
    <div class="molecule m1">⚛️</div>
    <div class="molecule m2">🧪</div>
    <div class="molecule m3">⚗️</div>
    <div class="molecule m4">🧫</div>
    """

    result_html = ""

    if request.method == "POST":
        try:
            x1 = float(request.form["x1"])
            x2 = float(request.form["x2"])
            P1 = float(request.form["P1"])
            P2 = float(request.form["P2"])

            Pbulle = x1 * P1 + x2 * P2
            y1 = (x1 * P1) / Pbulle
            y2 = (x2 * P2) / Pbulle

            result_html = f"""
            <div class="card">
                <h3>📊 Résultats thermodynamiques</h3>

                <div class="result-grid">
                    <div class="box">Pbulle<br><b>{Pbulle:.4f}</b></div>
                    <div class="box">y1<br><b>{y1:.4f}</b></div>
                    <div class="box">y2<br><b>{y2:.4f}</b></div>
                    <div class="box">Somme<br><b>{(y1+y2):.4f}</b></div>
                </div>
            </div>
            """
        except:
            result_html = "<div class='card'>❌ Erreur dans les données</div>"

    return STYLE + molecules + f"""
    <div class="header">
        <h1>⚗️ Calcul Thermodynamique</h1>
        <p>1ère Année en Procédés et Ingénierie Chimique</p>
        <p>SANGARE AROUNA</p>
    </div>

    <div class="container">

        <div class="card">
            <h3>🧪 Entrée des paramètres</h3>

            <form method="POST">
                <div class="grid">
                    <input type="number" step="any" name="x1" placeholder="x1 benzène" required>
                    <input type="number" step="any" name="x2" placeholder="x2 toluène" required>
                    <input type="number" step="any" name="P1" placeholder="P1 pression vapeur" required>
                    <input type="number" step="any" name="P2" placeholder="P2 pression vapeur" required>
                </div>

                <button type="submit">⚗️ Calculer</button>
            </form>
        </div>

        {result_html}

        <div class="card">
            <a href="/logout">🚪 Se déconnecter</a>
        </div>

    </div>
    """


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)


