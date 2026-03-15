from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from dotenv import load_dotenv
import psycopg2
import json
import os


load_dotenv()
client=Groq(api_key=os.environ.get("groq_key"))
app=Flask(__name__)
CORS(app)

def get_db():
    return psycopg2.connect(
        host=os.environ.get("DB_HOST"),
        database=os.environ.get("DB_NAME"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD")
    )


@app.route('/analyze', methods=["GET", "POST"])
def analyze():
    data=request.get_json()
    product=data['product']

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": """Analyze sentiment for this product.
                Return ONLY JSON array, nothing else:
                [{"review": "...", "sentiment": "positive/negative/neutral"}]
                Minimum 20 reviews."""
            },
            {
                "role": "user",
                "content": f"analyze reviews for {product}"
            }
        ]
    )
    

    text = response.choices[0].message.content
    text=text.strip().replace("```json","").replace("```","")
    review=json.loads(text)


    positive=0
    for r in review:
        if (r['sentiment']=='positive'):
            positive+=1
    negative=0
    for r in review:
        if (r['sentiment']=='negative'):
            negative+=1
    
    neutral=20-(positive+negative)

    verdict=""
    if positive>negative:
        verdict="Postive"
    elif  negative>positive:
        verdict="Negative"
    else:
        verdict="Neutral"


    conn=get_db()
    cursor=conn.cursor()
    cursor.execute(
        "INSERT INTO products (name,verdict,positive,negative,neutral) VALUES (%s,%s,%s,%s,%s)",
        (product,verdict,positive,negative,neutral)

    )

    conn.commit()
    cursor.close()
    conn.close()

    

    return jsonify({
        "product":product,
        "verdict":verdict,
        "positive":positive,
        "negative":negative,
        "neutral":neutral

    })

@app.route('/history', methods=['GET'])
def history():
    conn=get_db()
    cursor=conn.cursor()
    cursor.execute("""
        SELECT name,verdict,positive,negative,neutral FROM products
        ORDER BY id DESC
        LIMIT 5
    """)

    rows=cursor.fetchall()
    cursor.close()
    conn.close()
    history=[]
    for r in rows:
        history.append({
            "product":r[0],
            "verdict":r[1],
            "positive":r[2],
            "negative":r[3],
            "neutral":r[4],


    })
        
    return jsonify({"history": history})


        
        






    # print(review)
if __name__=='__main__':
    app.run(debug=True)

    
