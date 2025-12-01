"""тест"""
from django.test import TestCase
from django.contrib.auth.models import User
from .models import Author, Category, Post, Comment


class ModelTests(TestCase):
    """тест"""

    def setUp(self) -> None:
        """тест"""
        self.user: User = User.objects.create_user(
            username='testuser',
            password='testpass'
        )
        self.author: Author = Author.objects.create(user=self.user)
        self.category: Category = Category.objects.create(name='спорт')

    def test_author_creation(self) -> None:
        """тест"""
        self.assertEqual(self.author.user.username, 'testuser')
        self.assertEqual(self.author.rating, 0)

    def test_category_creation(self) -> None:
        """тест"""
        self.assertEqual(self.category.name, 'спорт')

    def test_post_creation(self) -> None:
        """тест"""
        post: Post = Post.objects.create(
            author=self.author,
            post_type='NW',
            title='тест новость',
            content='тест содержание'
        )
        self.assertEqual(post.title, 'тест новость')
        self.assertEqual(post.author.user.username, 'testuser')

    def test_post_preview(self) -> None:
        """тест"""
        post: Post = Post.objects.create(
            author=self.author,
            post_type='AR',
            title='тест статья',
            content='короткий текст'
        )
        self.assertEqual(post.preview(), 'короткий текст')

    def test_comment_creation(self) -> None:
        """тест"""
        post: Post = Post.objects.create(
            author=self.author,
            post_type='NW',
            title='тест новость',
            content='тест содержание'
        )
        comment: Comment = Comment.objects.create(
            post=post,
            user=self.user,
            text='тест комментарий'
        )
        self.assertEqual(comment.text, 'тест комментарий')
        self.assertEqual(comment.user.username, 'testuser')

    def test_post_like_dislike(self) -> None:
        """тест"""
        post: Post = Post.objects.create(
            author=self.author,
            post_type='NW',
            title='тест новость',
            content='тест содержание',
            rating=5
        )
        post.like()
        self.assertEqual(post.rating, 6)
        post.dislike()
        self.assertEqual(post.rating, 5)

    def test_comment_like_dislike(self) -> None:
        """тест"""
        post: Post = Post.objects.create(
            author=self.author,
            post_type='NW',
            title='тест новость',
            content='тест содержание'
        )
        comment: Comment = Comment.objects.create(
            post=post,
            user=self.user,
            text='тест комментарий',
            rating=3
        )
        comment.like()
        self.assertEqual(comment.rating, 4)
        comment.dislike()
        self.assertEqual(comment.rating, 3)

    def test_author_update_rating(self) -> None:
        """тест"""
        post: Post = Post.objects.create(
            author=self.author,
            post_type='NW',
            title='тест новость',
            content='тест содержание',
            rating=5
        )
        Comment.objects.create(
            post=post,
            user=self.user,
            text='тест комментарий',
            rating=3
        )
        self.author.update_rating()
        self.assertGreaterEqual(self.author.rating, 0)
