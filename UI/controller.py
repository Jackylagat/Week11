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
        grafo = self._model.createGraph()
        self._view._lst_result.controls.clear()
        self._view._lst_result.controls.append(ft.Text(f'{grafo}'))

        self._view._lst_result.update()
