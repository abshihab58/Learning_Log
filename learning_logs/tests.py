from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Topic


class NewTopicTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='topic-owner', password='test-password')
        self.client.force_login(self.user)

    def test_saves_topic_with_current_user_as_owner(self):
        response = self.client.post(
            reverse('learning_logs:new_topic'),
            {'text': 'Physics'},
        )

        self.assertRedirects(response, reverse('learning_logs:topics'))
        self.assertTrue(
            Topic.objects.filter(text='Physics', owner=self.user).exists()
        )
