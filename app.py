from flask import Flask, render_template, request


app = Flask(__name__)

tours = [
    {
        "title": "Вечірній Поділ: таємниці старих вулиць",
        "city": "Київ",
        "description": "Пішохідна прогулянка історичними провулками з легендами старого Києва.",
        "price": "450 грн",
        "date": "10.01.2027",
        "image": "podil.jpg"
    },
    {
        "title": "Майстер-клас із гончарства",
        "city": "Опішня",
        "description": "Знайомство з традиційною керамікою та ліплення власного виробу на колі.",
        "price": "700 грн",
        "date": "12.01.2027",
        "image": "pottery.jpg"
    },
    {
        "title": "Кавові дворики Львова",
        "city": "Львів",
        "description": "Маршрут затишними кав’ярнями з історіями про галицьку кавову культуру.",
        "price": "520 грн",
        "date": "16.01.2027",
        "image": "lviv.jpg"
    },
    {
        "title": "Сироварня та дегустація в Карпатах",
        "city": "Яремче",
        "description": "Екскурсія крафтовою сироварнею з дегустацією місцевих сирів.",
        "price": "650 грн",
        "date": "18.01.2027",
        "image": "cheese.jpg"
    }
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tours')
def tours_page():
    return render_template('tours.html', tours=tours)

@app.route('/booking', methods=['GET', 'POST'])
def booking_page():
    if request.method == 'GET':
        return render_template('booking.html', tours=tours)
    if request.method == 'POST':
        name = request.form.get("name")
        user_email = request.form.get("email")
        tour_title = request.form.get("title")
        people = request.form.get("people")
        return render_template(
            'booking.html',
            tours=tours,
            submitted=True,
            name=name,
            user_email=user_email,
            tour_title=tour_title,
            people=people,
        )

@app.route('/about')
def about_page():
    return render_template('about.html', tours=tours)


if __name__ == "__main__":
    app.run(debug=True)