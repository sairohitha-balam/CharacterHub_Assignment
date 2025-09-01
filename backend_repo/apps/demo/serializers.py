# # TODO There's certainly more than one way to do this task, so take your pick.

from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Post, Comment

class AuthorSerializer(serializers.ModelSerializer):
    """ Serializer for the author's username. """
    class Meta:
        model = User
        fields = ['username']

class CommentSerializer(serializers.ModelSerializer):
    """ Serializer for individual comments. """
    author = AuthorSerializer(read_only=True)
    class Meta:
        model = Comment
        fields = ['id', 'text', 'timestamp', 'author']

class PostSerializer(serializers.ModelSerializer):
    """ Main serializer for posts, including nested comments. """
    author = AuthorSerializer(read_only=True)
    comment_count = serializers.IntegerField(read_only=True)
    comments = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id', 'text', 'timestamp', 'author', 'comment_count', 'comments']

    def get_comments(self, obj):
        """ Retrieve the 3 most recent comments for a post. """
        latest_comments = obj.comments.order_by('-timestamp')[:3]
        return CommentSerializer(latest_comments, many=True).data