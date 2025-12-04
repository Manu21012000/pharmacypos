from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication, BasicAuthentication

from .agent import get_sql_agent


class CsrfExemptSessionAuthentication(SessionAuthentication):
    """
    DRF's SessionAuthentication enforces CSRF, which blocks our JS fetch calls
    even for logged-in users. This variant skips CSRF while still requiring
    a valid authenticated session.
    """

    def enforce_csrf(self, request):
        return  # Skip CSRF checks


class AgentQueryView(APIView):
    """
    POST endpoint that accepts a natural language question and
    delegates to the LangChain SQL agent.
    """

    authentication_classes = [CsrfExemptSessionAuthentication, BasicAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        question = request.data.get("question") or request.data.get("q") or ""
        if not question:
            return Response({"detail": "Question is required."}, status=400)

        agent = get_sql_agent()
        result = agent.run(question)
        return Response(result)
