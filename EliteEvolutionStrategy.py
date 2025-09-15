from random import uniform, gauss


class EliteEvolutionStrategy:
    def __init__(self, mu, lmbd, sigma):
        self._mu = mu
        self._lmbd = lmbd
        self._sigma = sigma
        self._solutions = []
        self._offsprings = []
        self._func = None
        self._arg_area = None

    def _prepare(self):
        for i in range(self._mu):
            temp_item = uniform(self._arg_area[0], self._arg_area[1]), uniform(self._arg_area[0], self._arg_area[1])
            self._solutions.append(temp_item)

    def _get_best(self):
        global_pull = self._solutions + self._offsprings
        rate = {}
        for i in range(len(global_pull)):
            rate[global_pull[i]] = self._func(global_pull[i][0], global_pull[i][1])

        sorted_items = sorted(rate.items(), key=lambda item: item[1])
        rate = dict(sorted_items)
        k = list(rate.keys())
        return k[:self._mu]

    def _get_offsprings_for_parent(self, parent_ind):
        for i in range(self._lmbd):
            new_el_1 = self._solutions[parent_ind][0] + gauss(0, self._sigma)
            new_el_2 = self._solutions[parent_ind][1] + gauss(0, self._sigma)
            while ((new_el_1 in self._arg_area) and (new_el_2 in self._arg_area)):
                new_el_1 = self._solutions[parent_ind][0] + gauss(0, self._sigma)
                new_el_2 = self._solutions[parent_ind][1] + gauss(0, self._sigma)
            self._offsprings.append((new_el_1, new_el_2))

    def run(self, func, arg_area, iter):
        self._func = func
        self._arg_area = arg_area
        self._prepare()
        iteration_values = []
        for i in range(iter):
            for s in range(len(self._solutions)):
                self._get_offsprings_for_parent(s)
            self._solutions = self._get_best()
            self._offsprings.clear()
            iteration_values.append(self._solutions[0])
        return self._solutions[0], iteration_values
