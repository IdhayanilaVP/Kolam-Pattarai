from flask import Flask, request, jsonify, send_from_directory
import subprocess
import sys

app = Flask(__name__, static_folder=".", static_url_path="")
@app.route('/')
def main():
    return send_from_directory(".", "main.html")

# ---------------- Home Route ----------------
@app.route('/')
def index():
    return send_from_directory(".", "index.html")

# ---------------- Run Divine Kolam ----------------
@app.route('/run_divine', methods=['POST'])
def run_divine():
    data = request.get_json() or {}
    module = data.get("module")  # "krishna" or "hanuman" or "vinayagar"

    if not module:
        return jsonify({"status": "error", "message": "No module specified"})
    
    if module not in ["krishna", "hanuman", "vinayagar"]:
        return jsonify({"status": "error", "message": "Invalid divine module"})

    try:
        subprocess.Popen([sys.executable, f"{module}.py"])
        return jsonify({"status": "ok", "message": f"{module.capitalize()} Kolam opened in new window"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ---------------- Run Kalaichithiram ----------------
@app.route('/run_kalaichithiram', methods=['POST'])
def run_kalaichithiram():
    data = request.get_json()
    design = data.get("design")

    cmd = [sys.executable, "kalaichithiram.py", design]

    if design == "1":  # Spiral
        cmd.extend([data.get("outerLoop"), data.get("innerLoop"), data.get("startSize")])
    elif design == "2":  # Square Circle
        cmd.extend([data.get("sideLength"), data.get("rotationAngle"),
                    data.get("forwardStep"), data.get("layers")])
    try:
        subprocess.Popen(cmd)
        return jsonify({"status": "ok", "message": "Kolam opened in new window"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ---------------- Run Interweave ----------------
@app.route("/run_interweave", methods=["POST"])
def run_interweave():
    data = request.json
    design_type = data.get("design_type")
    kolam_style = data.get("kolam_style")
    kolam_number = data.get("kolam_number") or ""

    try:
        subprocess.Popen([sys.executable, "run_interweave_plot.py", design_type, kolam_style, str(kolam_number)])
        return jsonify({"status": "ok", "message": "Kolam window opened!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ---------------- Run Muggu Canvas ----------------
@app.route("/run_muggucanvas", methods=["POST"])
def run_muggucanvas():
    data = request.get_json()
    module = data.get("module")  # "square", "diamond", "rectangle", "kolamplayground"

    try:
        if module == "square":
            dots = int(data.get("dots", 5))
            subprocess.Popen([sys.executable, "muggucanvas_runner.py", "square", str(dots)])
        elif module == "diamond":
            middle = int(data.get("middleRow", 5))
            subprocess.Popen([sys.executable, "muggucanvas_runner.py", "diamond", str(middle)])
        elif module == "rectangle":
            rows = int(data.get("rows", 5))
            cols = int(data.get("cols", 5))
            subprocess.Popen([sys.executable, "muggucanvas_runner.py", "rectangle", str(rows), str(cols)])
        elif module == "kolamplayground":
            subprocess.Popen([sys.executable, "muggucanvas_runner.py", "kolamplayground"])
        else:
            return jsonify({"status": "error", "message": "Invalid module"})
        
        return jsonify({"status": "ok", "message": "Kolam window opened!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ---------------- Run Mandela ----------------
@app.route("/run_mandela", methods=["POST"])
def run_mandela():
    try:
        subprocess.Popen([sys.executable, "mandela.py"])
        return jsonify({"status": "ok", "message": "Mandela Art opened!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ---------------- Run Cartoon ----------------
@app.route("/run_cartoon", methods=["POST"])
def run_cartoon():
    data = request.json
    module = data.get("module")  # "doremon", "shinchan", "pikachu" , "naruto" , "spongebob" , "batman"
    if module not in ["doremon", "shinchan", "pikachu" , "naruto" , "spongebob" , "batman"]:
        return jsonify({"status": "error", "message": "Invalid cartoon selected"})

    try:
        subprocess.Popen([sys.executable, f"{module}.py"])
        return jsonify({"status": "ok", "message": f"{module.capitalize()} is generating... Check the Turtle window."})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
