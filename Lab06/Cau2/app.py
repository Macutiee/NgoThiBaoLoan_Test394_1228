from flask import Flask, render_template, request, jsonify
from playfair import PlayFairCipher

app = Flask(__name__)

# --------------------- MAIN ROUTE ---------------------
@app.route("/")
def home():
    return render_template('index.html')

# --------------------- ROUTES PLAYFAIR ---------------------
@app.route("/playfair")
def playfair():
    return render_template('playfair.html')
@app.route('/api/playfair/creatematrix', methods=['POST'])
def playfair_creatematrix():
        data = request.json  
        key = data.get('key', '') 
        playfair_cipher = PlayFairCipher()
        playfair_matrix = playfair_cipher.create_playfair_matrix(key) 
        return jsonify({"playfair_matrix": playfair_matrix})

@app.route("/playfair/encrypt", methods=['POST'])
def playfair_encrypt():
    text = request.form['inputPlainText']
    key = request.form['inputKeyPlain']
    playfair_cipher = PlayFairCipher()
    playfair_matrix = playfair_cipher.create_playfair_matrix(key)
    encrypted_text = playfair_cipher.playfair_encrypt(text, playfair_matrix)
    return f"text: {text}<br>/key: {key}<br>/encrypted text: {encrypted_text}"

@app.route("/playfair/decrypt", methods=['POST'])
def playfair_decrypt():
    text = request.form['inputCipherText']
    key = request.form['inputKeyCipher']
    playfair_cipher = PlayFairCipher()
    playfair_matrix = playfair_cipher.create_playfair_matrix(key)
    decrypted_text = playfair_cipher.playfair_decrypt(text, playfair_matrix)
    return f"text: {text}<br>/key: {key}<br>/decrypted text: {decrypted_text}"

# --------------------- MAIN FUNCTION ---------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)