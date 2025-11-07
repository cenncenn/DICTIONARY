from flask import Flask, render_template, request
import pyodbc

app = Flask(__name__)

# SQL Server connection
server = 'DESKTOP-5BK7Q3K\\SQLEXPRESS'
database = 'MiniDictionary'
conn_str = (
    f'DRIVER={{SQL Server}};'
    f'SERVER={server};'
    f'DATABASE={database};'
    f'Trusted_Connection=yes;'
)

# -------------------------
# Search in Words table
# -------------------------
def search_word(word):
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Words WHERE Word = ?", (word.lower(),))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {
            "Word": row.Word,
            "Meaning": row.Meaning,
            "Synonyms": row.Synonyms,
            "Antonyms": row.Antonyms,
            "RelatedWords": row.RelatedWords
        }
    return None

# -------------------------
# save search history
# -------------------------
def save_search_history(word):
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO SearchHistory (word) VALUES (?)",
        (word.lower(),)
    )
    conn.commit()
    conn.close()

# -------------------------
# Flask route
# -------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        keyword = request.form.get("keyword")
        result = search_word(keyword)   # dictionary search
        save_search_history(keyword)    # log search
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)