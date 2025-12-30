from flask import Blueprint, render_template, request, redirect, session
from utils.auth import autenticar
from models.user_model import criar_usuario

auth_routes = Blueprint("auth", __name__)

@auth_routes.route("/")
def home():
    return redirect("/dashboard") if "user" in session else redirect("/login")

@auth_routes.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if autenticar(request.form["username"], request.form["password"]):
            session["user"] = request.form["username"]
            return redirect("/admission")
    return render_template("login.html")

@auth_routes.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        criar_usuario(
            request.form["username"],
            request.form["password"]
        )
        return redirect("/login")
    return render_template("register.html")

@auth_routes.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@auth_routes.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")
    return redirect("/admission")
