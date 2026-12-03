import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

    def handleCreateGraph(self, e):
        grafo = self._model.createGraph()

        # Qua metto nella listview il grafo completo
        self._view._lst_result.controls.clear()
        self._view._lst_result.controls.append(ft.Text(f'{grafo}'))

        # Qua gestisco le collaborazioni più frequenti
        top_collabs = self._model.getTopCollaborators()
        for c in top_collabs:
            self._view._lst_result.append(ft.Text(f'{c}'))

        self._view.update_page()




    def handleConnectedComponent(self, e):

        if self._model.grafo is None:
            self._view.alert('Devi prima creare il grafo!')
            return

        autore = self._view.txt_AuthorId.value
        try:
            id_autore = int(autore)

        except:
            self._view.alert('Devi inserire un intero!')

        if id_autore not in self._model.dizionario_autori:
            self._view.alert('Devi inserire un id valido!')
            return

        nodo_sorgente = self._model.dizionario_autori[id_autore]
        albero = self._model.calcolaComponenteConnessa(nodo_sorgente)

        lista = self._model.visita_in_profondita_ricorsiva(nodo_sorgente)






        self._view._lst_result.update()
