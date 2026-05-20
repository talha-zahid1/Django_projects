from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc,context):
    resp=exception_handler(exc,context)
    if resp is not None:
        return Response(
            {
               'status':False,
               'error':resp.data
            },status=resp.status_code
        )
    return Response({
        'status':False,
        'error':'Internal Server Error'
    },status=status.HTTP_500_INTERNAL_SERVER_ERROR)