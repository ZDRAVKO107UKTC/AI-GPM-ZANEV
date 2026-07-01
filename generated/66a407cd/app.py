from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kindergarten.db'
db = SQLAlchemy(app)

class Kindergarten(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(15))
    email = db.Column(db.String(255))

class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(255))

class Gallery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    description = db.Column(db.Text)
    image_url = db.Column(db.String(255))
    upload_date = db.Column(db.DateTime, default=datetime.utcnow)

class BlogPost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    content = db.Column(db.Text, nullable=False)
    author_name = db.Column(db.String(100))
    publish_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_published = db.Column(db.Boolean, default=False)

class BlogComment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('blog_post.id'), nullable=False)
    user_name = db.Column(db.String(100), nullable=False)
    comment_text = db.Column(db.Text, nullable=False)
    comment_date = db.Column(db.DateTime, default=datetime.utcnow)

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text, nullable=False)
    contact_date = db.Column(db.DateTime, default=datetime.utcnow)

class EnrollmentQuery(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(15))
    message = db.Column(db.Text, nullable=False)
    query_date = db.Column(db.DateTime, default=datetime.utcnow())
    is_processed = db.Column(db.Boolean, default=False)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/services')
def services():
    services = Service.query.all()
    return render_template('services.html', services=services)

@app.route('/gallery')
def gallery():
    images = Gallery.query.all()
    return render_template('gallery.html', images=images)

@app.route('/blog')
def blog():
    posts = BlogPost.query.filter_by(is_published=True).order_by(BlogPost.publish_date.desc()).all()
    return render_template('blog.html', posts=posts)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        new_contact = Contact(name=name, email=email, message=message)
        db.session.add(new_contact)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('contact.html')

@app.route('/enroll', methods=['GET', 'POST'])
def enroll():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        message = request.form['message']
        new_query = EnrollmentQuery(name=name, email=email, phone=phone, message=message)
        db.session.add(new_query)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('enroll.html')

@app.route('/blog/<int:post_id>/comments', methods=['GET', 'POST'])
def blog_comments(post_id):
    post = BlogPost.query.get_or_404(post_id)
    if request.method == 'POST':
        user_name = request.form['user_name']
        comment_text = request.form['comment_text']
        new_comment = BlogComment(post_id=post.id, user_name=user_name, comment_text=comment_text)
        db.session.add(new_comment)
        db.session.commit()
        return redirect(url_for('blog_post', post_id=post.id))
    comments = BlogComment.query.filter_by(post_id=post.id).all()
    return render_template('blog_comments.html', post=post, comments=comments)

@app.route('/blog/<int:post_id>', methods=['GET'])
def blog_post(post_id):
    post = BlogPost.query.get_or_404(post_id)
    return render_template('blog_post.html', post=post)

if __name__ == '__main__':
    app.run(debug=True)
