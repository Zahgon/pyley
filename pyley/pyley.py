import json
import requests

class CayleyResponse(object):

    def __init__(self, raw_response, result):
        self.r = raw_response
        self.result = result


class CayleyClient(object):

    def __init__(self, url="http://localhost:64210", version="v1"):
        self.url = "%s/api/%s/query/gizmo" % (url, version)
        self.write_url = "%s/api/%s/write" % (url, version)
        self.delete_url = "%s/api/%s/delete" % (url, version)


    def add_query_limit(self, limit):
        pass


    def Send(self, query):
        pass


    def AddQuad(self, subject, predicate, object_, label=None):
        pass


    def AddQuads(self, quads):
        pass


    def DeleteQuad(self, subject, predicate, object_, label=None):
        pass
        

    def DeleteQuads(self, quads):
        pass


class _GizmoQuery(object):
    queryDeclarations = None

    def __init__(self):
        self.queryDeclarations = []


    def __str__(self):
        return ".".join([str(d) for d in self.queryDeclarations])


    def _put(self, token, *parameters):
        pass


class GraphObject(object):
    def V(self):
        pass


    def V(self, *node_ids):
        pass


    def M(self):
        pass


    def Vertex(self):
        pass
    

    def Vertex(self, *node_ids):
        pass


    def Morphism(self):
        pass


    def Emit(self, data):
        pass


class _Path(_GizmoQuery):

    def __init__(self, parent):
        _GizmoQuery.__init__(self)
        self._put(parent)


    def Out(self, predicate=None, tags=None):
        pass


    def In(self, predicate=None, tags=None):
        pass


    def Both(self, predicate=None, tags=None):
        pass


    def _bounds(self, method, predicate=None, tags=None):
        pass


    def _format_input_bounds(self, value):
        pass


    def Is(self, *nodes):
        pass


    def Has(self, predicate, object):
        pass


    def HasR(self, predicate, object):
        pass


    def Tag(self, *tags):
        pass

    def Back(self, tag):
        pass


    def Save(self, predicate, tag):
        pass


    def Intersect(self, query):
        pass


    def Union(self, query):
        pass


    def Follow(self, query):
        pass


    def FollowR(self, query):
        pass


    def build(self):
        pass


class _Vertex(_Path):

    def All(self):
        pass


    def GetLimit(self, limit):
        pass


class _Morphism(_Path):
    pass


class _QueryDefinition(object):

    def __init__(self, token, *parameters):
        self.token = token
        self.parameters = parameters


    def __str__(self):
        if len(self.parameters) > 0:
            return str(self.token) % self.parameters
        else:
            return str(self.token)
