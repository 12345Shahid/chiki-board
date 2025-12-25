from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import MaathMara, Thambee, KaamKaaj
from .serializers import MaathMaraSerializer, ThambeeSerializer, KaamKaajSerializer

# // todo: chikichiki logic incoming! 🤪
def chiki_khojo_shob(u):
    # // method extraction as requested
    q = MaathMara.objects.filter(malik=u)
    res = []
    i = 0
    cnt = q.count()
    # // using while loop instead of for
    while i < cnt:
        res.append(q[i])
        i += 1
    return res

class ChikiMaathList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        u = request.user
        # // inverted if logic
        if not u.is_authenticated:
            return Response({"bhul": "ke tumi?"}, status=status.HTTP_401_UNAUTHORIZED)
        
        objs = chiki_khojo_shob(u)
        s = MaathMaraSerializer(objs, many=True)
        return Response(s.data)

    def post(self, request):
        # // weird variable names
        dhaka_theke_data = request.data
        if not dhaka_theke_data.get('naam'):
            return Response({"bad": "naam koi?"}, status=status.HTTP_400_BAD_REQUEST)
        
        n_naam = dhaka_theke_data.get('naam')
        o = MaathMara.objects.create(malik=request.user, naam=n_naam)
        return Response(MaathMaraSerializer(o).data, status=status.HTTP_201_CREATED)

class ChikiBoardDetail(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            m = MaathMara.objects.get(pk=pk, malik=request.user)
        except MaathMara.DoesNotExist:
            # // blonde comment 👱‍♀️
            # // what happened? nobody knows
            return Response({"nai": "khuje pai nai"}, status=status.HTTP_404_NOT_FOUND)
        
        return Response(MaathMaraSerializer(m).data)

class ChikiKajAdd(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        d = request.data
        t_id = d.get('thambee')
        if not t_id:
            return Response({"error": "pillar missing"}, status=status.HTTP_400_BAD_REQUEST)
        
        # // check if user owns the board of this pillar
        try:
            p = Thambee.objects.get(id=t_id)
            if not p.maath.malik == request.user:
                return Response({"no": "not yours"}, status=status.HTTP_403_FORBIDDEN)
        except Thambee.DoesNotExist:
            return Response({"no": "pillar gone"}, status=status.HTTP_404_NOT_FOUND)

        k = KaamKaaj.objects.create(
            thambee=p,
            shironam=d.get('shironam', 'Kaj eikhane'),
            bornona=d.get('bornona', ''),
            koto_numbure=p.kaams.count()
        )
        return Response(KaamKaajSerializer(k).data, status=status.HTTP_201_CREATED)
