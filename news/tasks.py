from celery import shared_task
from datetime import datetime, timedelta
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from .models import Post, Category
from news.templatetags.custom_filters import hide_forbidden


@shared_task
def hello():
    import time
    time.sleep(10)
    print("hello world")


@shared_task
def weekly_newsletter():
    week_ago = datetime.now() - timedelta(days=7)
    posts = Post.objects.filter(created_at__gte=week_ago, post_type='AR')

    for category in Category.objects.all():
        cat_posts = posts.filter(categories=category)
        if not cat_posts.exists():
            continue

        subs = category.subscribers.all()
        if not subs.exists():
            continue

        for user in subs:
            if user.email:
                html = render_to_string(
                    'email/weekly_news.html',
                    {
                        'category': category.name,
                        'posts': cat_posts,
                        'username': user.username,
                    }
                )

                msg = EmailMultiAlternatives(
                    subject=f'новые статьи в категории {category.name}',
                    body='',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[user.email],
                )
                msg.attach_alternative(html, "text/html")
                msg.send()


@shared_task
def send_new_post_notification(post_id):
    post = Post.objects.get(id=post_id)
    categories = post.categories.all()

    for category in categories:
        for user in category.subscribers.all():
            if user.email:
                html = render_to_string(
                    'email/new_post_notification.html',
                    {
                        'post': post,
                        'username': user.username,
                    }
                )

                msg = EmailMultiAlternatives(
                    subject = f'новая статья {hide_forbidden(post.title)}',
                    body='',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    to=[user.email],
                )
                msg.attach_alternative(html, "text/html")
                msg.send()
