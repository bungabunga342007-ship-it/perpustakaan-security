from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Fungsi Caesar Cipher
def caesar_cipher(teks, kunci):
    hasil = ""

    for huruf in teks:
        if huruf.isalpha():
            dasar = ord('A') if huruf.isupper() else ord('a')
            hasil += chr(
                (ord(huruf) - dasar + kunci) % 26 + dasar
            )
        else:
            hasil += huruf

    return hasil


# Halaman utama
@app.route("/")
def home():
    return render_template("index.html")


# Proses enkripsi dan dekripsi
@app.route("/proses", methods=["POST"])
def proses():
    data = request.get_json()

    teks = data.get("teks", "")
    kunci = int(data.get("kunci", 3))
    mode = data.get("mode", "")

    if mode == "enkripsi":
        hasil = caesar_cipher(teks, kunci)
    elif mode == "dekripsi":
        hasil = caesar_cipher(teks, -kunci)
    else:
        return jsonify({"error": "Mode tidak valid"}), 400

    return jsonify({"hasil": hasil})


if __name__ == "__main__":
    app.run(debug=True)