from flask import Flask, request, render_template_string

app = Flask(__name__)

SECRET_NUMBER = 42

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Guess the Number CTF</title>
</head>
<body>
    <h1>Guess the Number!</h1>
    <p>I'm thinking of a number between 1 and 100. Can you guess it?</p>
    <form method="get">
        <input type="number" name="guess" min="1" max="100" required>
        <button type="submit">Guess</button>
    </form>
    {% if message %}
        <p><strong>{{ message }}</strong></p>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET'])
def guess_the_number():
    message = ""
    guess_str = request.args.get('guess')

    if guess_str:
        try:
            guess = int(guess_str)
            if guess < SECRET_NUMBER:
                message = "Too low!"
            elif guess > SECRET_NUMBER:
                message = "Too high!"
            else:
                message = f"Congratulations! You found it! The flag is: flag{{w3lc0me_t0_th3_m4ch1n3}}"
        except ValueError:
            message = "That's not a valid number."

    return render_template_string(HTML_TEMPLATE, message=message)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
