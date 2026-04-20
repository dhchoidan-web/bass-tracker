from flask import Flask, render_template, jsonify
from database import Session, Item
from crawler import crawl
from apscheduler.schedulers.background import BackgroundScheduler

app = Flask(__name__)

def update_items():
    session = Session()
    data = crawl()

    for d in data:
        old = session.query(Item).filter_by(title=d["title"]).first()

        if old:
            old.last_price = old.price
            if d["price"] != old.price:
                old.price = d["price"]
        else:
            new = Item(
                title=d["title"],
                price=d["price"],
                last_price=d["price"],
                link=d["link"]
            )
            session.add(new)

    session.commit()
    session.close()

scheduler = BackgroundScheduler()
scheduler.add_job(update_items, 'cron', hour=12, minute=0)
scheduler.start()

@app.route("/")
def index():
    session = Session()
    items = session.query(Item).all()
    session.close()
    return render_template("index.html", items=items)

@app.route("/crawl")
def manual():
    update_items()
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

