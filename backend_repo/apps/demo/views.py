# # TODO There's certainly more than one way to do this task, so take your pick.

from django.db.models import Count
from rest_framework.generics import ListAPIView
from rest_framework.pagination import PageNumberPagination
from .models import Post
from .serializers import PostSerializer


class StandardResultsSetPagination(PageNumberPagination):
    """ Defines the page size for the infinite scroll feature. """
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

class PostListWithCommentsView(ListAPIView):
    serializer_class = PostSerializer
    pagination_class = StandardResultsSetPagination

    def get_queryset(self):
        return Post.objects.select_related('author').annotate(
            comment_count=Count('comments')
        ).order_by('-timestamp')

# =============================================================================
# ANSWER TO THE FOLLOW-UP QUESTION
# =============================================================================
#
# Q: Instead of sorting comments by timestamp, how would you fetch 3 random
#    comments associated with a given post?
#
# A: To fetch 3 random comments, leverage the Django ORM's random ordering.
#    This line needs to be changed `serializers.py`:
#        latest_comments = obj.comments.order_by('-timestamp')[:3]
#    To this:
#        latest_comments = obj.comments.order_by('?')[:3]
#
#    The `order_by('?')` call instructs the database to order records
#    randomly. While effective, it can be slow on large datasets.
#
# =============================================================================