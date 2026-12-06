from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Task, Category


class TaskModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='TestPass123!'
        )

    def test_task_creation(self):
        task = Task.objects.create(
            user=self.user,
            title='Complete Django Project'
        )

        self.assertEqual(task.title, 'Complete Django Project')
        self.assertEqual(task.status, 'Pending')
        self.assertEqual(task.priority, 'Medium')

    def test_category_creation(self):
        category = Category.objects.create(
            user=self.user,
            name='Study'
        )

        self.assertEqual(category.name, 'Study')
        self.assertEqual(category.user, self.user)


class AuthenticationTests(TestCase):

    def test_login_page_loads(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_register_page_loads(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 302)

    def test_authenticated_user_can_open_dashboard(self):
        user = User.objects.create_user(
            username='dashboarduser',
            password='TestPass123!'
        )
        self.client.login(
            username='dashboarduser',
            password='TestPass123!'
        )

        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)


class TaskViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='taskuser',
            password='TestPass123!'
        )

        self.other_user = User.objects.create_user(
            username='otheruser',
            password='TestPass123!'
        )

        self.task = Task.objects.create(
            user=self.user,
            title='My First Task'
        )

        self.client.login(
            username='taskuser',
            password='TestPass123!'
        )

    def test_task_list_shows_own_tasks(self):
        response = self.client.get(reverse('task_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'My First Task')

    def test_user_cannot_view_other_users_task(self):
        other_task = Task.objects.create(
            user=self.other_user,
            title='Private Task'
        )

        response = self.client.get(
            reverse('task_detail', args=[other_task.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_user_can_view_own_task(self):
        response = self.client.get(
            reverse('task_detail', args=[self.task.pk])
        )

        self.assertEqual(response.status_code, 200)

    def test_user_can_delete_own_task(self):
        response = self.client.post(
            reverse('task_delete', args=[self.task.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Task.objects.filter(pk=self.task.pk).exists()
        )


class CategoryViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='categoryuser',
            password='TestPass123!'
        )

        self.other_user = User.objects.create_user(
            username='othercategoryuser',
            password='TestPass123!'
        )

        self.category = Category.objects.create(
            user=self.user,
            name='Personal'
        )

        self.client.login(
            username='categoryuser',
            password='TestPass123!'
        )

    def test_category_list_loads(self):
        response = self.client.get(reverse('category_list'))
        self.assertEqual(response.status_code, 200)

    def test_user_cannot_view_other_users_category(self):
        other_category = Category.objects.create(
            user=self.other_user,
            name='Private'
        )

        response = self.client.get(
            reverse('category_detail', args=[other_category.pk])
        )

        self.assertEqual(response.status_code, 404)