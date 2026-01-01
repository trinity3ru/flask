from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
import os

import logging
from logging.handlers import RotatingFileHandler

logging.basicConfig(
    filename="all.log",
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO)

logger = logging.getLogger(__name__)
handler = RotatingFileHandler(filename="server.log", maxBytes=1024 * 1024, backupCount=5)
handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

app = Flask(__name__)

app.config['TEMPLATES_AUTO_RELOAD'] = True

@app.route('/')
 
# def index():
    # return render_template('index.html')
def index():
    
    return render_template('index.html', caption='About Alex', content="Glad to meet you!")

@app.route('/blog')
 
# def index():
    # return render_template('index.html')
def blog():
    app.logger.info("Подготовка данных для статей блога")
    # Подготовка данных для статей блога
    articles = [
        {
            "title": "Будущее Low-Code разработки",
            "date": "12 декабря 2025",
            "link": "https://example.com/blog/1",
            "text": "Low-code платформы становятся все более популярными в мире разработки. В этой статье я расскажу о том, как они изменят индустрию в ближайшие годы и какие преимущества они предоставляют бизнесу..."
        },
        {
            "title": "5 причин выбрать OutSystems",
            "date": "5 декабря 2025",
            "link": "https://example.com/blog/2",
            "text": "После нескольких лет работы с различными low-code платформами, я выделил 5 ключевых причин, почему OutSystems остается моим выбором номер один для корпоративных решений..."
        },
        {
            "title": "Как автоматизировать бизнес-процессы с помощью Power Platform",
            "date": "28 ноября 2025",
            "link": "https://example.com/blog/3",
            "text": "В этой статье я поделюсь практическим руководством по автоматизации бизнес-процессов с использованием Power Platform. Вы узнаете о лучших практиках и подходах к созданию эффективных решений..."
        }
    ]

    return render_template('blog.html',
                            caption="My blog",
                            content="something about me",
                            articles=articles)

@app.route('/contact')
 
# def index():
    # return render_template('index.html')
def contact():
    
    return render_template('contact.html', content ="how to write me")


@app.errorhandler(404)
def page_not_found(error):
    app.logger.error("Страница не найдена", error)
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(error):
    return "Ошибка сервера. Зайдите позже", 500

@app.errorhandler(403)
def forbidden(error):
    return "Доступ запрещен", 403 

# def hello(name):
#     return f"Hello, {name}"

@app.before_request
def log_request():
    app.logger.info(f"Send request to server {request.method} {request.url}")

if __name__ == '__main__':
    app.run(debug=True)