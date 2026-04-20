from django.test import TestCase
from django.urls import reverse
from .models import Todo


class TodoViewsTest(TestCase):
    def test_index_shows_todos(self):
        t1 = Todo.objects.create(title='First Task')
        t2 = Todo.objects.create(title='Second Task')

        resp = self.client.get(reverse('todos:index'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, t1.title)
        self.assertContains(resp, t2.title)

    def test_add_creates_todo_and_redirects(self):
        data = {'title': 'New Task'}
        resp = self.client.post(reverse('todos:add'), data)
        # should redirect to index
        self.assertEqual(resp.status_code, 302)
        self.assertTrue(Todo.objects.filter(title='New Task').exists())

    def test_update_toggles_completion(self):
        todo = Todo.objects.create(title='Toggle Task', isCompleted=False)
        # mark as completed
        resp = self.client.post(reverse('todos:update', args=[todo.id]), {'isCompleted': 'on'})
        self.assertEqual(resp.status_code, 302)
        todo.refresh_from_db()
        self.assertTrue(todo.isCompleted)

        # unmark (no isCompleted in POST)
        resp = self.client.post(reverse('todos:update', args=[todo.id]), {})
        self.assertEqual(resp.status_code, 302)
        todo.refresh_from_db()
        self.assertFalse(todo.isCompleted)

    def test_delete_removes_todo(self):
        todo = Todo.objects.create(title='To be deleted')
        resp = self.client.get(reverse('todos:delete', args=[todo.id]))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=todo.id).exists())
