from test_functions import *
from EliteEvolutionStrategy import EliteEvolutionStrategy
from RegularEvolutionStrategy import RegularEvolutionStrategy

def test_function(x, y):
    return (((x * x - 2 * x + 1) * math.sin(10 * x)) / x)

m, l, s = 4, 40, 1e-6
regular_es = RegularEvolutionStrategy(m, l, s)
elite_es = EliteEvolutionStrategy(m, l, s)
print(f'Парметри: μ = {m}, λ = {l}, std = {s} ')
print('_' * 50)
opt_1_2, it_val2 = elite_es.run(test_function, [-3, 3], 20000)

print(f'Оптимум в стратегії (λ + μ): {opt_1_2}; значення функції: {test_function(opt_1_2[0], opt_1_2[1])}')


#
#
#
# print(f'Функція Растрінга')
# print('_' * 50)
# opt_1_1, it_val1 = regular_es.run(rastring_function, [-5.12, 5.12], s)
# opt_1_2, it_val2 = elite_es.run(rastring_function, [-5, 5], 100)
# y_1_1 = [rastring_function(i[0], i[1]) for i in it_val1]
# y_1_2 = [rastring_function(i[0], i[1]) for i in it_val2]
# print(f'Таблична точка мінімуму: {0, 0}')
# print(f'Табличний мінімум: {rastring_function(0, 0)}')
#
# print(f'Оптимум в стратегії (λ, μ): {opt_1_1}; значення функції: {rastring_function(opt_1_1[0], opt_1_1[1])}')
# print(f'Оптимум в стратегії (λ + μ): {opt_1_2}; значення функції: {rastring_function(opt_1_2[0], opt_1_2[1])}')
# print('_' * 50)
# print(f'Функція Леві №13')
# print('_' * 50)
# opt_2_1, it_val3 = regular_es.run(levi_13, [-10, 10], s)
# opt_2_2, it_val4 = elite_es.run(levi_13, [-10, 10], 100)
# y_2_1 = [levi_13(i[0], i[1]) for i in it_val3]
# y_2_2 = [levi_13(i[0], i[1]) for i in it_val4]
# print(f'Таблична точка мінімуму: {1, 1}')
# print(f'Табличний мінімум: {levi_13(1, 1)}')
#
# print(f'Оптимум в стратегії (λ, μ): {opt_2_1}; значення функції: {levi_13(opt_2_1[0], opt_2_1[1])}')
# print(f'Оптимум в стратегії (λ + μ): {opt_2_2}; значення функції: {levi_13(opt_2_2[0], opt_2_2[1])}')
# print('_' * 50)
# print(f'Функція Стибільського-Танга')
# print('_' * 50)
#
# opt_3_1, it_val5 = regular_es.run(stebilsky_tango, [-5, 5], s)
# opt_3_2, it_val6 = elite_es.run(stebilsky_tango, [-5, 5], 100)
# y_3_1 = [stebilsky_tango(i[0], i[1]) for i in it_val5]
# y_3_2 = [stebilsky_tango(i[0], i[1]) for i in it_val6]
# print(f'Таблична точка мінімуму: {-2.9, -2.9}')
# print(f'Табличний мінімум: {stebilsky_tango(-2.9, -2.9)}')
#
# print(f'Оптимум в стратегії (λ, μ): {opt_3_1}; значення функції: {stebilsky_tango(opt_3_1[0], opt_3_1[1])}')
# print(f'Оптимум в стратегії (λ + μ): {opt_3_2}; значення функції: {stebilsky_tango(opt_3_2[0], opt_3_2[1])}')
#
# get_plot([i for i in range(len(it_val1))], y_1_1, 'Стратегія (λ, μ) для функції Растрігіна')
# get_plot([i for i in range(len(it_val2))], y_1_2, 'Стратегія (λ + μ) для функції Растрігіна')
# get_plot([i for i in range(len(it_val3))], y_2_1, 'Стратегія (λ, μ) для функції Леві №13')
# get_plot([i for i in range(len(it_val4))], y_2_2, 'Стратегія (λ + μ) для функції Леві №13')
# get_plot([i for i in range(len(it_val5))], y_3_1, 'Стратегія (λ, μ) для функції Стибільського-Танга')
# get_plot([i for i in range(len(it_val6))], y_3_2, 'Стратегія (λ + μ) для функції Стибільського-Танга')
