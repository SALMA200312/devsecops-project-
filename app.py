import os, sqlite3, socket
from flask import Flask, request, jsonify
app = Flask(__name__); DB="/tmp/users.db"
def init_db():
    con=sqlite3.connect(DB); con.execute("DROP TABLE IF EXISTS users")
    con.execute("CREATE TABLE users (id INTEGER, name TEXT, role TEXT)")
    con.executemany("INSERT INTO users VALUES (?,?,?)",[(1,"alice","admin"),(2,"bob","user")])
    con.commit(); con.close()
@app.route("/user")
def user():
    name=request.args.get("name","")
    con=sqlite3.connect(DB)
    rows=con.execute("SELECT * FROM users WHERE name = ?",(name,)).fetchall()
    con.close(); return jsonify(rows)
@app.route("/dns")
def dns():
    host=request.args.get("host","localhost")
    try: return jsonify(socket.gethostbyname_ex(host))
    except socket.gaierror: return jsonify({"error":"resolution failed"}),400
if __name__=="__main__":
    init_db(); app.run(host=os.environ.get("APP_HOST","127.0.0.1"),port=5000)
