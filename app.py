from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html lang="uk">
<head><meta charset="utf-8"><title>Арифметична прогресія (Білет 23)</title></head>
<body style="font-family: sans-serif; max-width: 500px; margin: 40px auto;">
    <h3>Абрамов Максим Вікторович</h3>
    <h2>n-й елемент прогресії (a = 2, d = 3)</h2>
    <form method="post">
        <label>Введіть n (n &ge; 0): <input type="number" name="n" required></label>
        <button type="submit">Обчислити</button>
    </form>
    {% if result is not none %}
        <p style="color: green;"><strong>Результат a<sub>{{ n }}</sub> = {{ result }}</strong></p>
    {% endif %}
    {% if error %}
        <p style="color: red;"><strong>Помилка: {{ error }}</strong></p>
    {% endif %}
</body>
</html>
"""


def nth_element(n: int) -> int:
    if n < 0:
        raise ValueError("Значення n не може бути від'ємним (n < 0)")
    return 2 + 3 * (n - 1)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    n_val = None
    if request.method == "POST":
        try:
            n_val = int(request.form.get("n", ""))
            result = nth_element(n_val)
        except ValueError as err:
            error = str(err)
    return render_template_string(HTML_TEMPLATE, result=result, error=error, n=n_val)


@app.route("/api/progression", methods=["GET"])
def api_progression():
    try:
        n = int(request.args.get("n", ""))
        return jsonify({"n": n, "value": nth_element(n)})
    except ValueError as err:
        return jsonify({"error": str(err)}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)