from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from todo.models import Tag, Task


class ModelTests(TestCase):
    def test_tag_str(self: "ModelTests") -> None:
        tag = Tag.objects.create(name="Backend")
        self.assertEqual(str(tag), "Backend")

    def test_task_str(self: "ModelTests") -> None:
        long_text = "x" * 70
        task = Task.objects.create(content=long_text)
        self.assertEqual(str(task), long_text[:50])

    def test_task_default_ordering(self: "ModelTests") -> None:
        now = timezone.now()
        older_not_done = Task.objects.create(
            content="Older undone",
            is_done=False,
        )
        Task.objects.filter(pk=older_not_done.pk).update(
            created_at=now - timedelta(hours=2)
        )

        newer_not_done = Task.objects.create(
            content="Newer undone",
            is_done=False,
        )
        Task.objects.filter(pk=newer_not_done.pk).update(
            created_at=now - timedelta(hours=1)
        )

        done_task = Task.objects.create(content="Done task", is_done=True)
        Task.objects.filter(pk=done_task.pk).update(created_at=now)

        ordered_ids = list(Task.objects.values_list("pk", flat=True))
        self.assertEqual(
            ordered_ids,
            [newer_not_done.pk, older_not_done.pk, done_task.pk],
        )


class TaskViewTests(TestCase):
    def test_task_list_ordering(self: "TaskViewTests") -> None:
        now = timezone.now()
        undone_old = Task.objects.create(content="Undone old", is_done=False)
        Task.objects.filter(pk=undone_old.pk).update(
            created_at=now - timedelta(minutes=20)
        )

        undone_new = Task.objects.create(content="Undone new", is_done=False)
        Task.objects.filter(pk=undone_new.pk).update(
            created_at=now - timedelta(minutes=10)
        )

        done_task = Task.objects.create(content="Done task", is_done=True)
        Task.objects.filter(pk=done_task.pk).update(created_at=now)

        response = self.client.get(reverse("todo:task-list"))
        self.assertEqual(response.status_code, 200)
        tasks = list(response.context["tasks"])
        self.assertEqual(
            [task.pk for task in tasks],
            [undone_new.pk, undone_old.pk, done_task.pk],
        )

    def test_toggle_task_status_post(self: "TaskViewTests") -> None:
        task = Task.objects.create(content="Toggle me", is_done=False)
        url = reverse("todo:task-toggle", kwargs={"pk": task.pk})

        response = self.client.post(url)
        self.assertEqual(response.status_code, 302)
        task.refresh_from_db()
        self.assertTrue(task.is_done)

        response_again = self.client.post(url)
        self.assertEqual(response_again.status_code, 302)
        task.refresh_from_db()
        self.assertFalse(task.is_done)

    def test_toggle_task_status_get_returns_405(
        self: "TaskViewTests",
    ) -> None:
        task = Task.objects.create(content="GET not allowed", is_done=False)
        url = reverse("todo:task-toggle", kwargs={"pk": task.pk})

        response = self.client.get(url)
        self.assertEqual(response.status_code, 405)

    def test_toggle_task_status_unknown_pk_returns_404(
        self: "TaskViewTests",
    ) -> None:
        url = reverse("todo:task-toggle", kwargs={"pk": 999999})
        response = self.client.post(url)
        self.assertEqual(response.status_code, 404)
