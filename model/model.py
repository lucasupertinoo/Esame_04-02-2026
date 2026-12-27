import networkx as nx
from database.dao import DAO
from operator import itemgetter
from itertools import combinations

class Model:
    def __init__(self):
        self.G = nx.DiGraph()
        self.artists = {}

    def get_ruoli(self):
        lista_ruoli = []
        ruoli = DAO.get_role()
        for ruolo in ruoli or []:
            lista_ruoli.append(ruolo)
        return lista_ruoli

    def build_graph(self, ruolo):
        self.G.clear()
        artisti = DAO.get_artist(ruolo)

        if artisti is None:
            return
        self.artists = {oggetto.artist_id: oggetto for oggetto in artisti}

        for artista in artisti:
            if artista not in self.G.nodes():
                self.G.add_node(artista)

        for a1, a2 in combinations(artisti,2):   # Importa combinations o permutations quando vuoi tutte le coppie
            peso = self.calcolapeso(a1,a2)
            if peso < 0:
                self.G.add_edge(a1, a2, weight=abs(peso))
            elif peso > 0:
                self.G.add_edge(a2, a1, weight=abs(peso))
        return True

    def calcolapeso(self, a1, a2):
        return a1.num_objects - a2.num_objects

    def classifica(self):
        classifica = []
        for artista in self.G.nodes():
            delta = self.calcoladelta(artista)
            classifica.append((artista,delta))
        classifica.sort(reverse=True, key=itemgetter(1))
        return classifica


    def calcoladelta(self, artista):
        if artista not in self.G.nodes():
            return
        peso_entranti = self.G.in_degree(artista, weight="weight")
        peso_uscenti = self.G.out_degree(artista, weight="weight")
        delta = peso_uscenti - peso_entranti
        return delta
