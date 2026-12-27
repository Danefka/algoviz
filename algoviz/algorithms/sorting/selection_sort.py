from algoviz.algorithms.spec import Algorithm
from algoviz.traces.array_trace import ArrayTrace

ID = "selection_sort"

def build(values):
    trace = ArrayTrace(values, ID)
    for i in range(len(values) - 1):
        for j in range(i + 1, len(values)):
            left, right = trace.compare(i, j)
            if left > right:
                trace.swap(i, j)
    return trace.finish()



ALGORITHM = Algorithm(
    id=ID,
    title="Сортировка выбором",
    category="Сортировки",
    description="Минимальный элемент выбирается и помещается в начало неотсортированной части.",
    input_type="integer_array", visualization="array",
    example="7, 3, 9, 1, 5, 2",
    build=build,
)
