import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def load_interface(self):
        self._view.load_interface()
        ruoli = self._model.get_ruoli()
        self._view.popola_dropdown_ruolo(ruoli)

    def handle_crea_grafo(self, e):
        ruolo = self._view.dd_ruolo.value

        if ruolo is None:
            self._view.show_alert("Inserisci un ruolo")
            return

        if not self._model.build_graph(ruolo):
            self._view.show_alert("Errore di accesso al database")
            return
        self._view.list_risultato.controls.clear()

        self._view.list_risultato.controls.append(
            ft.Text(f" Numero di nodi: {self._model.G.number_of_nodes()}"))
        self._view.list_risultato.controls.append(
            ft.Text(f" Numero di collegamenti: {self._model.G.number_of_edges()}"))

        self._view.dd_ruolo.value = None
        self._view.btn_classifica.disabled = False
        self._view.update()

    def handle_classifica(self, e):
        classifica = self._model.classifica()
        if not classifica:
            self._view.show_alert("Nessun artista presente!")
            return

        self._view.list_risultato.controls.clear()

        for artista in classifica:
            nome = artista[0]
            delta = artista[1]
            self._view.list_risultato.controls.append(ft.Text(f"{nome} -> {delta}"))

        self._view.update()
